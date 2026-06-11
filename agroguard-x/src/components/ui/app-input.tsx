import { Pressable, StyleSheet, TextInput, type TextInputProps, type ViewStyle } from 'react-native';
import { useState, type ReactNode } from 'react';

import { ThemedText } from '@/components/themed-text';
import { useTheme } from '@/hooks/use-theme';
import { Spacing } from '@/constants/theme';

export interface AppInputProps extends TextInputProps {
  label?: string;
  helperText?: string;
  error?: string;
  left?: ReactNode;
  right?: ReactNode;
  containerStyle?: ViewStyle;
  inputStyle?: ViewStyle;
  showRevealToggle?: boolean;
}

export function AppInput({
  label,
  helperText,
  error,
  left,
  right,
  secureTextEntry,
  showRevealToggle = false,
  style,
  containerStyle,
  inputStyle,
  ...rest
}: AppInputProps) {
  const theme = useTheme();
  const [isSecure, setIsSecure] = useState(secureTextEntry ?? false);

  const hasError = Boolean(error);
  const borderColor = hasError ? '#D0443D' : theme.backgroundSelected;

  const showToggle = showRevealToggle && secureTextEntry;

  return (
    <Pressable style={[styles.container, { backgroundColor: theme.backgroundElement, borderColor }, containerStyle]}>
      {label ? <ThemedText type="smallBold" style={styles.label}>{label}</ThemedText> : null}
      <Pressable style={styles.inputRow}>
        {left ? <Pressable style={styles.icon}>{left}</Pressable> : null}
        <TextInput
          placeholderTextColor={theme.textSecondary}
          style={[styles.input, { color: theme.text }, inputStyle]}
          underlineColorAndroid="transparent"
          selectionColor={theme.text}
          secureTextEntry={isSecure}
          {...rest}
        />
        {showToggle ? (
          <Pressable onPress={() => setIsSecure((value) => !value)} style={styles.icon}>
            <ThemedText type="smallBold" themeColor="textSecondary">{isSecure ? '•••' : '👁️'}</ThemedText>
          </Pressable>
        ) : null}
        {right ? <Pressable style={styles.icon}>{right}</Pressable> : null}
      </Pressable>
      {helperText ? <ThemedText type="small" themeColor="textSecondary" style={styles.helper}>{helperText}</ThemedText> : null}
      {hasError ? <ThemedText type="smallBold" themeColor="textSecondary" style={styles.error}>{error}</ThemedText> : null}
    </Pressable>
  );
}

const styles = StyleSheet.create({
  container: {
    borderRadius: 16,
    borderWidth: 1,
    padding: Spacing.two,
    marginBottom: Spacing.three,
  },
  label: {
    marginBottom: Spacing.one,
  },
  inputRow: {
    flexDirection: 'row',
    alignItems: 'center',
  },
  icon: {
    justifyContent: 'center',
    alignItems: 'center',
    minWidth: 28,
    marginRight: Spacing.two,
  },
  input: {
    flex: 1,
    minHeight: 44,
    fontSize: 16,
    padding: 0,
  },
  helper: {
    marginTop: Spacing.one,
  },
  error: {
    marginTop: Spacing.one,
    color: '#D0443D',
  },
});
