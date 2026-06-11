import { StyleSheet } from 'react-native';
import { useState } from 'react';
import { useForm, Controller } from 'react-hook-form';
import { z } from 'zod';
import { zodResolver } from '@hookform/resolvers/zod';
import { AppButton } from '@/components/ui/app-button';
import { AppInput } from '@/components/ui/app-input';
import { ThemedView } from '@/components/themed-view';

const schema = z.object({ email: z.string().email('Invalid email') });
type FormData = z.infer<typeof schema>;

export const ForgotPasswordScreen: React.FC = () => {
  const { control, handleSubmit, formState } = useForm<FormData>({ resolver: zodResolver(schema) });
  const { errors } = formState;
  const [loading, setLoading] = useState(false);

  const onSubmit = async (data: FormData) => {
    setLoading(true);
    try {
      alert('If this email exists, a reset link will be sent.');
    } catch (e) {
      alert('Request failed');
    } finally {
      setLoading(false);
    }
  };

  return (
    <ThemedView style={styles.container}>
      <Controller
        control={control}
        name="email"
        defaultValue=""
        render={({ field: { onChange, value } }) => (
          <AppInput label="Email" value={value} onChangeText={onChange} error={errors.email?.message} />
        )}
      />
      <AppButton title="Send Reset Link" onPress={handleSubmit(onSubmit)} loading={loading} />
    </ThemedView>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, padding: 16, justifyContent: 'center' },
});

export default ForgotPasswordScreen;
