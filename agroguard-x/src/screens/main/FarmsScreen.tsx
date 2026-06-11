import { StyleSheet } from 'react-native';
import { ThemedView } from '@/components/themed-view';
import { AppHeader } from '@/components/ui/app-header';
import { AppEmptyState } from '@/components/ui/app-empty-state';

const FarmsScreen: React.FC = () => {
  return (
    <ThemedView style={styles.container}>
      <AppHeader title="Farms" subtitle="Manage your farm locations" />
      <AppEmptyState
        title="No farms yet"
        subtitle="Add your first farm to see weather, diagnostics, and production summaries in one place."
      />
    </ThemedView>
  );
};

const styles = StyleSheet.create({ container: { flex: 1, padding: 16 } });

export default FarmsScreen;
