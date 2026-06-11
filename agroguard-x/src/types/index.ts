export type ApiResponse<T> = {
  success: boolean;
  data: T;
  message?: string;
};

export type Pagination = {
  count: number;
  next?: string | null;
  previous?: string | null;
};

export type User = {
  id: number;
  username: string;
  email?: string;
  first_name?: string;
  last_name?: string;
  avatar?: string;
};

export type AuthTokens = {
  access: string;
  refresh: string;
};
