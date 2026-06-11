import React from 'react';
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';
import DashboardScreen from '@/screens/main/DashboardScreen';
import FarmsScreen from '@/screens/main/FarmsScreen';
import DiagnosisScreen from '@/screens/main/DiagnosisScreen';
import ProfileScreen from '@/screens/main/ProfileScreen';
import { IconButton } from 'react-native-paper';

export type TabParamList = {
  Dashboard: undefined;
  Farms: undefined;
  Diagnosis: undefined;
  Profile: undefined;
};

const Tab = createBottomTabNavigator<TabParamList>();

const TabNavigator: React.FC = () => {
  return (
    <Tab.Navigator id="tab-navigator" screenOptions={{ headerShown: false }}>
      <Tab.Screen name="Dashboard" component={DashboardScreen} options={{ title: 'Dashboard' }} />
      <Tab.Screen name="Farms" component={FarmsScreen} options={{ title: 'Farms' }} />
      <Tab.Screen name="Diagnosis" component={DiagnosisScreen} options={{ title: 'Diagnose' }} />
      <Tab.Screen name="Profile" component={ProfileScreen} options={{ title: 'Profile' }} />
    </Tab.Navigator>
  );
};

export default TabNavigator;
