# Phase 1 — Application Foundation

Overview:
- Configure Axios API client, React Query, React Native Paper, React Navigation scaffold, TypeScript types, and providers.

Folder structure (relevant additions):
- src/
  - api/
    - axios.ts
  - providers/
    - AppProviders.tsx
  - navigation/
    - index.tsx
  - types/
    - index.ts

Architecture:
- AppProviders composes React Query (`QueryClientProvider`), React Native Paper (`PaperProvider`), and SafeArea (`SafeAreaProvider`).
- `api/axios.ts` centralizes HTTP configuration + error normalization.
- `navigation/index.tsx` is a minimal React Navigation scaffold to be expanded in Phase 3.
- Types under `src/types` define shared shapes (`ApiResponse`, `User`, `AuthTokens`).

Environment variables:
- Use `process.env.API_URL` during development (configure via `.env` or in Expo `app.config.js`).

Next steps validation checklist:
- Verify app starts in Expo
- Verify network calls use `api` instance
- Verify React Query hooks can be used inside screens
