// Ambient module declarations to satisfy TypeScript until proper packages are installed
declare module 'expo-router' {
  export const DarkTheme: any;
  export const DefaultTheme: any;
  export const ThemeProvider: any;
  export const Link: any;
  export type Href = any;
  const _default: any;
  export default _default;
}
declare module 'expo-router/ui' {
  export const Tabs: any;
  export const TabList: any;
  export const TabTrigger: any;
  export const TabSlot: any;
  export type TabTriggerSlotProps = any;
  export type TabListProps = any;
  const _default: any;
  export default _default;
}
declare module 'expo-router/unstable-native-tabs' {
  export const NativeTabs: any;
  const _default: any;
  export default _default;
}
declare module 'expo-symbols' {
  export const SymbolView: any;
  const _default: any;
  export default _default;
}
declare module 'axios' {
  const axios: any;
  export default axios;
  export type AxiosError = any;
  export type AxiosInstance = any;
  export type AxiosRequestConfig = any;
}
declare module '@tanstack/react-query' {
  export const QueryClient: any;
  export const QueryClientProvider: any;
  const _default: any;
  export default _default;
}
declare module 'react-hook-form' {
  export function useForm<T = any>(...args: any[]): any;
  export const Controller: any;
  const _default: any;
  export default _default;
}
declare module '@hookform/resolvers/zod' {
  export function zodResolver(...args: any[]): any;
  const _default: any;
  export default _default;
}
declare module 'react-native-paper' {
  export const Provider: any;
  export const DefaultTheme: any;
  export const IconButton: any;
  const _default: any;
  export default _default;
}
declare module '@react-native-async-storage/async-storage' {
  const anyExport: any;
  export default anyExport;
  export function getItem(...args: any[]): any;
  export function setItem(...args: any[]): any;
}
declare module '*.module.css' {
  const classes: { [key: string]: string };
  export default classes;
}

// Fallback for any other untyped modules
declare module '*';
