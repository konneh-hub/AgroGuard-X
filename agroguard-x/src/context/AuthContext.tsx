import React, { createContext, useContext, useEffect, useState } from 'react';
import { Alert } from 'react-native';
import authService from '@/services/auth.service';
import tokenStorage from '@/services/token.storage';
import { attachAuthInterceptors } from '@/api/axios';
import { resetRoot } from '@/navigation/RootNavigation';
import { User, AuthTokens } from '@/types';

type AuthContextType = {
  user: User | null;
  initializing: boolean;
  signIn: (username: string, password: string) => Promise<void>;
  signUp: (username: string, email: string | undefined, password: string) => Promise<void>;
  signOut: () => Promise<void>;
};

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [user, setUser] = useState<User | null>(null);
  const [initializing, setInitializing] = useState(true);

  const bootstrap = async () => {
    try {
      const tokens = await tokenStorage.loadTokens();
      if (tokens) {
        // attach interceptors with token getters and refresh logic
        attachAuthInterceptors({
          getAccessToken: () => tokens.access,
          refreshToken: async () => {
            try {
              const data = await authService.refreshToken(tokens.refresh);
              const newTokens: AuthTokens = { access: data.access, refresh: data.refresh ?? tokens.refresh };
              await tokenStorage.saveTokens(newTokens as any);
              return newTokens as any;
            } catch (e) {
              return null;
            }
          },
          onRefreshFailed: async () => {
            await tokenStorage.clearTokens();
            setUser(null);
          },
        });

        try {
          const profile = await authService.fetchProfile();
          setUser(profile);
        } catch (e) {
          // ignore profile fetch errors
        }
      }
    } catch (e) {
      // ignore
    } finally {
      setInitializing(false);
    }
  };

  useEffect(() => {
    bootstrap();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const signIn = async (username: string, password: string) => {
    const tokens = await authService.login({ username, password });
    const stored: AuthTokens = { access: tokens.access, refresh: tokens.refresh } as AuthTokens;
    await tokenStorage.saveTokens(stored as any);
    attachAuthInterceptors({
      getAccessToken: tokenStorage.getAccessToken,
      refreshToken: async () => {
        try {
          const data = await authService.refreshToken(stored.refresh);
          const newTokens: AuthTokens = { access: data.access, refresh: data.refresh ?? stored.refresh } as AuthTokens;
          await tokenStorage.saveTokens(newTokens as any);
          return newTokens as any;
        } catch (e) {
          return null;
        }
      },
      onRefreshFailed: async () => {
        await tokenStorage.clearTokens();
        setUser(null);
      },
    });
    const profile = await authService.fetchProfile();
    setUser(profile);
  };

  const signUp = async (username: string, email: string | undefined, password: string) => {
    const tokens = await authService.register({ username, email, password });
    const stored: AuthTokens = { access: tokens.access, refresh: tokens.refresh } as AuthTokens;
    await tokenStorage.saveTokens(stored as any);
    attachAuthInterceptors({
      getAccessToken: tokenStorage.getAccessToken,
      refreshToken: async () => {
        try {
          const data = await authService.refreshToken(stored.refresh);
          const newTokens: AuthTokens = { access: data.access, refresh: data.refresh ?? stored.refresh } as AuthTokens;
          await tokenStorage.saveTokens(newTokens as any);
          return newTokens as any;
        } catch (e) {
          return null;
        }
      },
      onRefreshFailed: async () => {
        await tokenStorage.clearTokens();
        setUser(null);
      },
    });
    const profile = await authService.fetchProfile();
    setUser(profile);
  };

  const signOut = async () => {
    try {
      await authService.logout();
    } catch (e) {
      // ignore logout errors
    }
    await tokenStorage.clearTokens();
    setUser(null);
    // Reset navigation to Auth stack
    try {
      resetRoot('Auth');
    } catch (e) {
      // ignore
    }
  };

  return (
    <AuthContext.Provider value={{ user, initializing, signIn, signUp, signOut }}>{children}</AuthContext.Provider>
  );
};

export const useAuthContext = () => {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error('useAuthContext must be used within AuthProvider');
  return ctx;
};

export default AuthContext;
