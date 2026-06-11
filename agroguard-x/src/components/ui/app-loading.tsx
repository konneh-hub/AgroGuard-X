import { ActivityIndicator, StyleSheet, type ViewStyle } from 'react-native';
import { ThemedView } from '@/components/themed-view';
import { useTheme } from '@/hooks/use-theme';
import { Spacing } from '@/constants/theme';

interface AppLoadingProps {
  message?: string;
  style?: ViewStyle;
}

export function AppLoading({ message = 'Loading...', style }: AppLoadingProps) {
  const theme = useTheme();

  return (
    <ThemedView style={[styles.container, style]}>
      <ActivityIndicator size="large" color={theme.text} />
    </ThemedView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    padding: Spacing.four,
  },
});
