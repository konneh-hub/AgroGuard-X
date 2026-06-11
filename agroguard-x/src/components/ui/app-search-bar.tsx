import { Pressable, StyleSheet, TextInput, type TextInputProps, type ViewStyle } from 'react-native';
import { SymbolView } from 'expo-symbols';

import { ThemedText } from '@/components/themed-text';
import { useTheme } from '@/hooks/use-theme';
import { Spacing } from '@/constants/theme';

export interface AppSearchBarProps extends TextInputProps {
  placeholder?: string;
  value: string;
  onChangeText: (text: string) => void;
  onClear?: () => void;
  containerStyle?: ViewStyle;
}

export function AppSearchBar({ placeholder = 'Search', value, onChangeText, onClear, style, containerStyle, ...rest }: AppSearchBarProps) {
  const theme = useTheme();
  const showClear = Boolean(onClear && value.length > 0);

  return (
    <Pressable style={[styles.container, { backgroundColor: theme.backgroundElement }, containerStyle]}>
      <ThemedText type="code" themeColor="textSecondary" style={styles.icon}>🔍</ThemedText>
      <TextInput
        placeholder={placeholder}
        placeholderTextColor={theme.textSecondary}
        style={[styles.input, { color: theme.text }, style]}
        value={value}
        onChangeText={onChangeText}
        underlineColorAndroid="transparent"
        selectionColor={theme.text}
        {...rest}
      />
      {showClear ? (
        <Pressable onPress={onClear} style={styles.icon}>
          <ThemedText type="smallBold" themeColor="textSecondary">✕</ThemedText>
        </Pressable>
      ) : null}
    </Pressable>
  );
}

const styles = StyleSheet.create({
  container: {
    flexDirection: 'row',
    alignItems: 'center',
    borderRadius: 16,
    paddingHorizontal: Spacing.three,
    minHeight: 48,
    gap: Spacing.two,
  },
  input: {
    flex: 1,
    fontSize: 16,
    paddingVertical: Spacing.two,
  },
  icon: {
    width: 24,
    alignItems: 'center',
    justifyContent: 'center',
  },
});
