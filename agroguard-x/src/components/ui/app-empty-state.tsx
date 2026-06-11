import React from 'react';
import { StyleSheet, type ViewStyle } from 'react-native';
import type { ReactNode } from 'react';
import { ThemedText } from '@/components/themed-text';
import { ThemedView } from '@/components/themed-view';
import { Spacing } from '@/constants/theme';

interface AppEmptyStateProps {
  title: string;
  subtitle?: string;
  icon?: ReactNode;
  containerStyle?: ViewStyle;
}

export function AppEmptyState({ title, subtitle, icon, containerStyle }: AppEmptyStateProps) {
  return (
    <ThemedView style={[styles.container, containerStyle]}>
      {icon}
      <ThemedText type="subtitle" style={styles.title}>{title}</ThemedText>
      {subtitle ? <ThemedText type="small" themeColor="textSecondary" style={styles.subtitle}>{subtitle}</ThemedText> : null}
    </ThemedView>
  );
}

const styles = StyleSheet.create({
  container: {
    borderRadius: 20,
    padding: Spacing.four,
    justifyContent: 'center',
    alignItems: 'center',
  },
  title: {
    textAlign: 'center',
    marginTop: Spacing.two,
  },
  subtitle: {
    textAlign: 'center',
    marginTop: Spacing.one,
  },
});
