import React from 'react';
import { NavigationContainer } from '@react-navigation/native';
import { createNativeStackNavigator } from '@react-navigation/native-stack';
import { useAuthContext } from '@/context/AuthContext';
import AuthNavigator from './AuthNavigator';
import { navigationRef } from './RootNavigation';
import linking from './linking';
import MainNavigator from './MainNavigator';

export type RootStackParamList = {
  Splash: undefined;
  Auth: undefined;
  Main: undefined;
};

const Stack = createNativeStackNavigator<RootStackParamList>();

export const RootNavigator = () => {
  const { initializing, user } = useAuthContext();

  return (
    <NavigationContainer ref={navigationRef} linking={linking}>
      <Stack.Navigator id="root-stack" screenOptions={{ headerShown: false }}>
        <Stack.Screen name="Splash" component={require('@/screens/auth/SplashScreen').default} />
        {!initializing && !user && <Stack.Screen name="Auth" component={AuthNavigator} />}
        {!initializing && user && <Stack.Screen name="Main" component={MainNavigator} />}
      </Stack.Navigator>
    </NavigationContainer>
  );
};

export default RootNavigator;
