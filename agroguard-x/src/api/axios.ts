import axios, { AxiosError, AxiosInstance, AxiosRequestConfig } from 'axios';

const API_URL = process.env.API_URL || 'http://localhost:8000';

export const api: AxiosInstance = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 30000,
});

// Allow consumers to attach auth behavior (provided by AuthContext)
type AttachAuthParams = {
  getAccessToken: () => Promise<string | null> | string | null;
  refreshToken: () => Promise<{ access: string; refresh?: string } | null>;
  onRefreshFailed: () => void;
};

let isRefreshing = false;
let failedQueue: Array<{ resolve: (val?: any) => void; reject: (err: any) => void; config: AxiosRequestConfig }> = [];

const processQueue = (error: any, token: string | null = null) => {
  failedQueue.forEach((prom) => {
    if (error) {
      prom.reject(error);
    } else {
      if (token && prom.config.headers) prom.config.headers['Authorization'] = `Bearer ${token}`;
      prom.resolve(prom.config);
    }
  });
  failedQueue = [];
};

export const attachAuthInterceptors = ({ getAccessToken, refreshToken, onRefreshFailed }: AttachAuthParams) => {
  api.interceptors.request.use(async (config) => {
    try {
      const token = await getAccessToken();
      if (token && config.headers) config.headers['Authorization'] = `Bearer ${token}`;
    } catch (e) {
      // ignore
    }
    return config;
  });

  api.interceptors.response.use(
    (res) => res,
    async (error: AxiosError & { config?: AxiosRequestConfig }) => {
      const originalConfig = error.config as AxiosRequestConfig | undefined;
      if (!originalConfig) return Promise.reject(error);

      if (error.response?.status === 401 && !originalConfig._retry) {
        if (isRefreshing) {
          return new Promise((resolve, reject) => {
            failedQueue.push({ resolve, reject, config: originalConfig });
          })
            .then((cfg) => api.request(cfg))
            .catch((err) => Promise.reject(err));
        }

        originalConfig._retry = true as any;
        isRefreshing = true;
        try {
          const tokens = await refreshToken();
          if (tokens?.access) {
            processQueue(null, tokens.access);
            return api.request({ ...originalConfig, headers: { ...(originalConfig.headers || {}), Authorization: `Bearer ${tokens.access}` } });
          }
        } catch (err) {
          processQueue(err, null);
          onRefreshFailed();
          return Promise.reject(err);
        } finally {
          isRefreshing = false;
        }
      }
      return Promise.reject(error);
    }
  );
};

// Basic response/error shape normalization helper
export const handleApiError = (error: any) => {
  if (error?.response) {
    return {
      status: error.response.status,
      data: error.response.data,
      message: error.response.data?.detail || error.message,
    };
  }
  return { status: 0, data: null, message: error?.message || 'Network error' };
};

export default api;
