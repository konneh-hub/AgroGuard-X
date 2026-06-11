import { StyleSheet } from 'react-native';
import { useState } from 'react';
import { useForm, Controller } from 'react-hook-form';
import { z } from 'zod';
import { zodResolver } from '@hookform/resolvers/zod';
import { useAuthContext } from '@/context/AuthContext';
import { AppButton } from '@/components/ui/app-button';
import { AppInput } from '@/components/ui/app-input';
import { ThemedView } from '@/components/themed-view';

const schema = z
  .object({
    username: z.string().min(1, 'Username is required'),
    email: z.string().email('Invalid email').optional(),
    password: z.string().min(6, 'Password must be at least 6 characters'),
    confirm: z.string().min(6),
  })
  .refine((d) => d.password === d.confirm, { message: 'Passwords do not match', path: ['confirm'] });

type FormData = z.infer<typeof schema>;

export const RegisterScreen: React.FC = () => {
  const { control, handleSubmit, formState } = useForm<FormData>({ resolver: zodResolver(schema) });
  const { errors } = formState;
  const auth = useAuthContext();
  const [loading, setLoading] = useState(false);

  const onSubmit = async (data: FormData) => {
    setLoading(true);
    try {
      await auth.signUp(data.username, data.email, data.password);
    } catch (e: any) {
      alert(e?.message || 'Registration failed');
    } finally {
      setLoading(false);
    }
  };

  return (
    <ThemedView style={styles.container}>
      <Controller
        control={control}
        name="username"
        defaultValue=""
        render={({ field: { onChange, value } }) => (
          <AppInput label="Username" value={value} onChangeText={onChange} error={errors.username?.message} />
        )}
      />
      <Controller
        control={control}
        name="email"
        defaultValue=""
        render={({ field: { onChange, value } }) => (
          <AppInput label="Email" value={value} onChangeText={onChange} error={errors.email?.message} />
        )}
      />
      <Controller
        control={control}
        name="password"
        defaultValue=""
        render={({ field: { onChange, value } }) => (
          <AppInput
            label="Password"
            value={value}
            onChangeText={onChange}
            secureTextEntry
            showRevealToggle
            error={errors.password?.message}
          />
        )}
      />
      <Controller
        control={control}
        name="confirm"
        defaultValue=""
        render={({ field: { onChange, value } }) => (
          <AppInput
            label="Confirm Password"
            value={value}
            onChangeText={onChange}
            secureTextEntry
            showRevealToggle
            error={errors.confirm?.message}
          />
        )}
      />
      <AppButton title="Register" onPress={handleSubmit(onSubmit)} loading={loading} />
    </ThemedView>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, padding: 16, justifyContent: 'center' },
});

export default RegisterScreen;
