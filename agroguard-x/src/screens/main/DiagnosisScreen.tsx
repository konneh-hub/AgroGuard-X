import { StyleSheet } from 'react-native';
import { ThemedView } from '@/components/themed-view';
import { AppHeader } from '@/components/ui/app-header';
import { AppEmptyState } from '@/components/ui/app-empty-state';

const DiagnosisScreen: React.FC = () => {
  return (
    <ThemedView style={styles.container}>
      <AppHeader title="AI Farm Doctor" subtitle="Upload a crop photo to detect pests and disease" />
      <AppEmptyState
        title="Diagnosis coming soon"
        subtitle="Soon you can upload photos of crops and receive actionable AI-powered recommendations."
      />
    </ThemedView>
  );
};

const styles = StyleSheet.create({ container: { flex: 1, padding: 16 } });

export default DiagnosisScreen;
