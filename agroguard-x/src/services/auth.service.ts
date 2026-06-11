import api from '@/api/axios';
import { AuthTokens, User } from '@/types';

type LoginPayload = { username: string; password: string };
type RegisterPayload = { username: string; email?: string; password: string };

export const login = async (payload: LoginPayload): Promise<AuthTokens> => {
  const res = await api.post('/api/auth/login/', payload);
  return res.data as AuthTokens;
};

export const register = async (payload: RegisterPayload): Promise<AuthTokens> => {
  const res = await api.post('/api/auth/register/', payload);
  return res.data as AuthTokens;
};

export const refreshToken = async (refresh: string): Promise<AuthTokens> => {
  const res = await api.post('/api/auth/token/refresh/', { refresh });
  return res.data as AuthTokens;
};

export const logout = async (): Promise<void> => {
  await api.post('/api/auth/logout/');
};

export const fetchProfile = async (): Promise<User> => {
  const res = await api.get('/api/auth/profile/');
  return res.data as User;
};

export default { login, register, refreshToken, logout, fetchProfile };
