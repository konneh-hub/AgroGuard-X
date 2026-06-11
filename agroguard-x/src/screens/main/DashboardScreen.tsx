import { StyleSheet } from 'react-native';
import { ThemedView } from '@/components/themed-view';
import { AppHeader } from '@/components/ui/app-header';
import { AppCard } from '@/components/ui/app-card';
import { AppButton } from '@/components/ui/app-button';
import { AppAvatar } from '@/components/ui/app-avatar';
import { ThemedText } from '@/components/themed-text';
import { useAuthContext } from '@/context/AuthContext';

const DashboardScreen: React.FC = () => {
  const { user, signOut } = useAuthContext();

  return (
    <ThemedView style={styles.container}>
      <AppHeader title="Dashboard" subtitle={`Welcome back${user?.first_name ? `, ${user.first_name}` : ''}`} />
      <AppCard title="Farm overview" subtitle="Inspect your weather, crops and diagnosis at a glance">
        <ThemedText type="small" themeColor="textSecondary">
          Your agriculture insights will appear here once you add farms and begin monitoring weather and crop health.
        </ThemedText>
      </AppCard>

      <AppCard title="Profile quick action" action={<AppButton title="Logout" variant="outline" onPress={signOut} />}>
        <AppAvatar initials={user?.username?.charAt(0).toUpperCase() || 'A'} />
        <ThemedText type="smallBold" style={styles.userName}>{user?.first_name || user?.username || 'Farmer'}</ThemedText>
        <ThemedText type="small" themeColor="textSecondary">{user?.email || 'No email available'}</ThemedText>
      </AppCard>
    </ThemedView>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, padding: 16 },
  userName: {
    marginTop: 12,
  },
});

export default DashboardScreen;
