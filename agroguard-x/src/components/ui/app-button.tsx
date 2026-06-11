import { ActivityIndicator, Pressable, StyleSheet, View, type PressableStateCallbackType, type ViewStyle } from 'react-native';
import { ThemedText } from '@/components/themed-text';
import { useTheme } from '@/hooks/use-theme';
import { Spacing } from '@/constants/theme';
import type { ReactNode } from 'react';
import type { PressableProps } from 'react-native';

export type AppButtonVariant = 'primary' | 'secondary' | 'outline' | 'ghost';
export type AppButtonSize = 'small' | 'medium' | 'large';

export interface AppButtonProps extends Omit<PressableProps, 'style'> {
  title: string;
  variant?: AppButtonVariant;
  size?: AppButtonSize;
  loading?: boolean;
  leading?: ReactNode;
  trailing?: ReactNode;
  style?: ViewStyle;
}

export function AppButton({
  title,
  variant = 'primary',
  size = 'medium',
  loading,
  disabled,
  leading,
  trailing,
  style,
  onPress,
  ...rest
}: AppButtonProps) {
  const theme = useTheme();
  const isDisabled = disabled || loading;

  const palette = {
    primary: {
      backgroundColor: theme.text,
      textColor: theme.background,
      borderColor: 'transparent',
    },
    secondary: {
      backgroundColor: theme.backgroundElement,
      textColor: theme.text,
      borderColor: 'transparent',
    },
    outline: {
      backgroundColor: 'transparent',
      textColor: theme.text,
      borderColor: theme.text,
    },
    ghost: {
      backgroundColor: 'transparent',
      textColor: theme.text,
      borderColor: 'transparent',
    },
  }[variant];

  return (
    <Pressable
      onPress={onPress}
      disabled={isDisabled}
      style={({ pressed }: PressableStateCallbackType) => [
        styles.button,
        styles[size],
        { backgroundColor: palette.backgroundColor, borderColor: palette.borderColor },
        pressed && !isDisabled && styles.pressed,
        isDisabled && styles.disabled,
        style,
      ]}
      {...rest}>
      {leading ? <View style={styles.leading}>{leading}</View> : null}
      <ThemedText
        type="smallBold"
        style={[styles.text, { color: palette.textColor, opacity: isDisabled ? 0.7 : 1 }]}> 
        {loading ? 'Loading...' : title}
      </ThemedText>
      {loading ? (
        <ActivityIndicator style={styles.indicator} color={palette.textColor} />
      ) : trailing ? <View style={styles.trailing}>{trailing}</View> : null}
    </Pressable>
  );
}

const styles = StyleSheet.create({
  button: {
    borderRadius: 14,
    borderWidth: 1,
    paddingVertical: Spacing.two,
    paddingHorizontal: Spacing.three,
    alignItems: 'center',
    justifyContent: 'center',
    flexDirection: 'row',
  },
  leading: {
    marginRight: Spacing.two,
  },
  trailing: {
    marginLeft: Spacing.two,
  },
  small: {
    minHeight: 38,
  },
  medium: {
    minHeight: 44,
  },
  large: {
    minHeight: 52,
  },
  pressed: {
    opacity: 0.75,
  },
  disabled: {
    opacity: 0.65,
  },
  text: {
    textAlign: 'center',
  },
  indicator: {
    marginLeft: Spacing.two,
  },
});
