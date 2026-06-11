const prefix = 'agx://';

const linking = {
  prefixes: [prefix],
  config: {
    screens: {
      Splash: 'splash',
      Auth: {
        screens: {
          Login: 'login',
          Register: 'register',
        },
      },
      Main: {
        screens: {
          Dashboard: 'dashboard',
          Farms: 'farms',
          Diagnosis: 'diagnosis',
          Profile: 'profile',
        },
      },
    },
  },
};

export default linking;
