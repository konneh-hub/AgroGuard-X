# Install Phase 1 dependencies

Run these commands in the project root (`agroguard-x`):

Using npm:

```bash
npm install axios @tanstack/react-query
npm install @react-navigation/native @react-navigation/native-stack
npm install react-native-paper react-native-safe-area-context
expo install react-native-gesture-handler react-native-reanimated react-native-screens
```

If using Expo managed workflow, prefer `expo install` for native modules.

Additions to `tsconfig.json` or Babel may be required for `react-native-reanimated` per its install guide.
