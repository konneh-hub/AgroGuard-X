import { StyleSheet } from 'react-native';
import { ThemedView } from '@/components/themed-view';
import { AppHeader } from '@/components/ui/app-header';
import { AppCard } from '@/components/ui/app-card';
import { AppAvatar } from '@/components/ui/app-avatar';
import { ThemedText } from '@/components/themed-text';
import { useAuthContext } from '@/context/AuthContext';

const ProfileScreen: React.FC = () => {
  const { user } = useAuthContext();

  return (
    <ThemedView style={styles.container}>
      <AppHeader title="Profile" subtitle="Your account details" />
      <AppCard>
        <AppAvatar initials={user?.username?.charAt(0).toUpperCase() || 'U'} size={72} />
        <ThemedText type="smallBold" style={styles.profileName}>{user?.first_name || user?.username || 'Farmer'}</ThemedText>
        <ThemedText type="small" themeColor="textSecondary">Email: {user?.email || 'not set'}</ThemedText>
      </AppCard>
    </ThemedView>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, padding: 16 },
  profileName: {
    marginTop: 12,
  },
});

export default ProfileScreen;
