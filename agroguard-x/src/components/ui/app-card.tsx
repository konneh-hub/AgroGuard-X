import React, { type ReactNode } from 'react';
import { Pressable, StyleSheet, type PressableProps, type ViewProps, type ViewStyle } from 'react-native';

import { ThemedText } from '@/components/themed-text';
import { ThemedView } from '@/components/themed-view';
import { Spacing } from '@/constants/theme';

interface AppCardProps extends ViewProps {
  title?: string;
  subtitle?: string;
  footer?: ReactNode;
  action?: ReactNode;
  onPress?: PressableProps['onPress'];
  containerStyle?: ViewStyle;
}

export function AppCard({ title, subtitle, footer, action, onPress, style, containerStyle, children, ...rest }: AppCardProps) {
  const Wrapper = onPress ? Pressable : ThemedView;
  const wrapperProps: Partial<PressableProps> = onPress ? { onPress } : {};

  return (
    <Wrapper
      style={[styles.card, containerStyle, style]}
      {...wrapperProps}
      {...(rest as ViewProps)}>
      <ThemedView style={styles.content}>
        {title ? <ThemedText type="smallBold" style={styles.title}>{title}</ThemedText> : null}
        {subtitle ? <ThemedText type="small" themeColor="textSecondary" style={styles.subtitle}>{subtitle}</ThemedText> : null}
        {children}
        {footer ? <ThemedView style={styles.footer}>{footer}</ThemedView> : null}
        {action ? <ThemedView style={styles.action}>{action}</ThemedView> : null}
      </ThemedView>
    </Wrapper>
  );
}

const styles = StyleSheet.create({
  card: {
    borderRadius: 20,
    overflow: 'hidden',
    borderWidth: 1,
    borderColor: 'rgba(0,0,0,0.05)',
    marginBottom: Spacing.four,
  },
  content: {
    padding: Spacing.four,
  },
  title: {
    marginBottom: Spacing.one,
  },
  subtitle: {
    marginBottom: Spacing.three,
  },
  footer: {
    marginTop: Spacing.three,
  },
  action: {
    marginTop: Spacing.three,
  },
});
