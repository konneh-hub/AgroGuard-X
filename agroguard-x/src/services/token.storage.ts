import AsyncStorage from '@react-native-async-storage/async-storage';

const STORAGE_KEY = '@agx:auth_tokens';

export type StoredTokens = {
  access: string;
  refresh: string;
};

let inMemoryTokens: StoredTokens | null = null;

export const saveTokens = async (tokens: StoredTokens) => {
  inMemoryTokens = tokens;
  try {
    await AsyncStorage.setItem(STORAGE_KEY, JSON.stringify(tokens));
  } catch (e) {
    // ignore or log
  }
};

export const loadTokens = async (): Promise<StoredTokens | null> => {
  if (inMemoryTokens) return inMemoryTokens;
  try {
    const raw = await AsyncStorage.getItem(STORAGE_KEY);
    if (!raw) return null;
    inMemoryTokens = JSON.parse(raw) as StoredTokens;
    return inMemoryTokens;
  } catch (e) {
    return null;
  }
};

export const clearTokens = async () => {
  inMemoryTokens = null;
  try {
    await AsyncStorage.removeItem(STORAGE_KEY);
  } catch (e) {
    // ignore
  }
};

export const getAccessToken = async () => {
  const t = await loadTokens();
  return t?.access ?? null;
};

export default { saveTokens, loadTokens, clearTokens, getAccessToken };
