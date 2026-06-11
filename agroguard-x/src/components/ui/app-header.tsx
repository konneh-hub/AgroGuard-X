import React, { type ReactNode } from 'react';
import { Pressable, StyleSheet, type ViewStyle } from 'react-native';

import { ThemedText } from '@/components/themed-text';
import { ThemedView } from '@/components/themed-view';
import { Spacing } from '@/constants/theme';
import { useTheme } from '@/hooks/use-theme';

export interface AppHeaderProps {
  title: string;
  subtitle?: string;
  right?: ReactNode;
  onBack?: () => void;
  containerStyle?: ViewStyle;
}

export function AppHeader({ title, subtitle, right, onBack, containerStyle }: AppHeaderProps) {
  const theme = useTheme();

  return (
    <ThemedView style={[styles.container, containerStyle]}>
      <ThemedView style={styles.row}>
        {onBack ? (
          <Pressable onPress={onBack} style={styles.backButton}>
            <ThemedText type="title" style={styles.backIcon}>{'<'} </ThemedText>
          </Pressable>
        ) : null}

        <ThemedView style={styles.textContainer}>
          <ThemedText type="subtitle" style={styles.title}>{title}</ThemedText>
          {subtitle ? <ThemedText type="small" themeColor="textSecondary">{subtitle}</ThemedText> : null}
        </ThemedView>
      </ThemedView>

      {right ? <ThemedView>{right}</ThemedView> : null}
    </ThemedView>
  );
}

const styles = StyleSheet.create({
  container: {
    paddingVertical: Spacing.three,
    paddingHorizontal: Spacing.four,
    borderBottomWidth: 1,
    borderColor: 'rgba(0,0,0,0.06)',
  },
  row: {
    flexDirection: 'row',
    alignItems: 'center',
  },
  backButton: {
    width: 42,
    height: 42,
    alignItems: 'center',
    justifyContent: 'center',
    borderRadius: 12,
    marginRight: Spacing.three,
  },
  backIcon: {
    fontSize: 24,
    lineHeight: 24,
  },
  textContainer: {
    flex: 1,
  },
  title: {
    marginBottom: Spacing.one,
  },
});
