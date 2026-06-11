# Phase 2 — Authentication Flow

Summary:
- Implemented AuthContext, token storage, Axios interceptors with refresh logic, auth services, hooks, and auth screens (Splash, Login, Register, Forgot Password).

Architecture:
- `AuthProvider` bootstraps auth from persisted tokens, attaches Axios interceptors via `attachAuthInterceptors`, and exposes `signIn`, `signUp`, and `signOut`.
- `token.storage` persists tokens in `AsyncStorage` with an in-memory cache.
- `auth.service` centralizes API calls to `/api/auth/*`.
- `api/axios.ts` implements a retry queue and `attachAuthInterceptors` for refreshing tokens and retrying requests.

User flow:
- App launches -> `SplashScreen` checks auth state. If authenticated -> Main; else -> Auth stack.
- Login/Register forms validate with Zod and React Hook Form; on success tokens stored and user profile fetched.

API flow:
- `login/register` => POST returns `{ access, refresh }` -> stored
- `fetchProfile` => GET `/api/auth/profile/` using `Authorization: Bearer <access>`
- On 401, Axios interceptor calls `/api/auth/token/refresh/` with refresh token, updates stored tokens and retries original request.

Folder changes:
- src/context/AuthContext.tsx
- src/services/token.storage.ts
- src/services/auth.service.ts
- src/screens/auth/{Splash,Login,Register,ForgotPassword}.tsx
- src/navigation/AuthNavigator.tsx
- src/hooks/useAuth.ts

Testing strategy:
- Start Expo and ensure Splash routes to Auth when no tokens exist.
- Attempt to register/login using backend (ensure backend running and CORS allowed).
- Inspect AsyncStorage (via debugger) for saved tokens after login.
- Trigger a 401 by expiring access token and confirm refresh flow attempts refresh and either succeeds (request retried) or signs out on refresh failure.

Notes on navigation behavior:
- Phase 3 will wire Main stack as bottom tabs and use a global navigation ref to allow `AuthProvider` to reset navigation after logout. This ensures the app returns to Auth screens immediately after sign out.

Install notes (Phase 2 deps):
```bash
npm install react-hook-form zod @hookform/resolvers @react-native-async-storage/async-storage
```
