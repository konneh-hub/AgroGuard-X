import { Pressable, StyleSheet, type ViewStyle } from 'react-native';
import { ThemedText } from '@/components/themed-text';
import { ThemedView } from '@/components/themed-view';
import { Spacing } from '@/constants/theme';

interface AppErrorProps {
  message: string;
  actionLabel?: string;
  onAction?: () => void;
  style?: ViewStyle;
}

export function AppError({ message, actionLabel, onAction, style }: AppErrorProps) {
  return (
    <ThemedView style={[styles.container, style]}>
      <ThemedText type="smallBold" style={styles.title}>Something went wrong</ThemedText>
      <ThemedText type="small" themeColor="textSecondary" style={styles.message}>{message}</ThemedText>
      {actionLabel && onAction ? (
        <Pressable style={styles.action} onPress={onAction}>
          <ThemedText type="smallBold">{actionLabel}</ThemedText>
        </Pressable>
      ) : null}
    </ThemedView>
  );
}

const styles = StyleSheet.create({
  container: {
    borderRadius: 20,
    padding: Spacing.four,
    borderWidth: 1,
    borderColor: '#D0443D',
  },
  title: {
    marginBottom: Spacing.one,
  },
  message: {
    marginBottom: Spacing.two,
  },
  action: {
    alignSelf: 'flex-start',
    paddingVertical: Spacing.one,
  },
});
