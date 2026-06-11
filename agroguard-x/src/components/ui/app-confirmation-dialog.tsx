import { StyleSheet, type ViewStyle } from 'react-native';
import { useMemo } from 'react';
import { ThemedText } from '@/components/themed-text';
import { ThemedView } from '@/components/themed-view';
import { Spacing } from '@/constants/theme';
import { AppButton } from '@/components/ui/app-button';

interface AppConfirmationDialogProps {
  visible: boolean;
  title: string;
  message: string;
  confirmLabel?: string;
  cancelLabel?: string;
  onConfirm: () => void;
  onCancel: () => void;
  style?: ViewStyle;
}

export function AppConfirmationDialog({
  visible,
  title,
  message,
  confirmLabel = 'Confirm',
  cancelLabel = 'Cancel',
  onConfirm,
  onCancel,
  style,
}: AppConfirmationDialogProps) {
  const buttons = useMemo(
    () => [
      { label: cancelLabel, variant: 'outline', action: onCancel },
      { label: confirmLabel, variant: 'primary', action: onConfirm },
    ],
    [cancelLabel, confirmLabel, onCancel, onConfirm],
  );

  if (!visible) {
    return null;
  }

  return (
    <ThemedView style={[styles.wrapper, style]}>
      <ThemedText type="subtitle" style={styles.title}>{title}</ThemedText>
      <ThemedText type="small" themeColor="textSecondary" style={styles.message}>{message}</ThemedText>
      <ThemedView style={styles.actions}>
        {buttons.map((button) => (
          <AppButton key={button.label} title={button.label} variant={button.variant as any} onPress={button.action} style={styles.button} />
        ))}
      </ThemedView>
    </ThemedView>
  );
}

const styles = StyleSheet.create({
  wrapper: {
    borderRadius: 24,
    padding: Spacing.four,
    borderWidth: 1,
    borderColor: 'rgba(0,0,0,0.08)',
  },
  title: {
    marginBottom: Spacing.one,
  },
  message: {
    marginBottom: Spacing.three,
  },
  actions: {
    flexDirection: 'row',
    justifyContent: 'flex-end',
  },
  button: {
    flex: 1,
    marginLeft: Spacing.two,
  },
});
