import React from 'react';
import { createNativeStackNavigator } from '@react-navigation/native-stack';
import TabNavigator from './TabNavigator';

const MainNavigator: React.FC = () => {
  return <TabNavigator />;
};

export default MainNavigator;
