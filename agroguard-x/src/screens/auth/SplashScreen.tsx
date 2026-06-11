import React, { useEffect } from 'react';
import { ActivityIndicator, View, StyleSheet } from 'react-native';
import { useAuthContext } from '@/context/AuthContext';
import { useNavigation } from '@react-navigation/native';

export const SplashScreen: React.FC = () => {
  const { initializing, user } = useAuthContext();
  const nav = useNavigation();

  useEffect(() => {
    if (!initializing) {
      if (user) {
        // @ts-ignore
        nav.reset({ index: 0, routes: [{ name: 'Main' }] });
      } else {
        // @ts-ignore
        nav.reset({ index: 0, routes: [{ name: 'Auth' }] });
      }
    }
  }, [initializing, user, nav]);

  return (
    <View style={styles.container}>
      <ActivityIndicator size="large" />
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, alignItems: 'center', justifyContent: 'center' },
});

export default SplashScreen;
