import React from 'react';
import { Modal, Pressable, StyleSheet, View, type ViewStyle } from 'react-native';
import { ThemedText } from '@/components/themed-text';
import { ThemedView } from '@/components/themed-view';
import { Spacing } from '@/constants/theme';
import { useTheme } from '@/hooks/use-theme';

export interface AppModalProps {
  visible: boolean;
  title?: string;
  subtitle?: string;
  onClose: () => void;
  children: React.ReactNode;
  contentStyle?: ViewStyle;
}

export function AppModal({ visible, title, subtitle, onClose, children, contentStyle }: AppModalProps) {
  const theme = useTheme();

  return (
    <Modal animationType="fade" transparent visible={visible} onRequestClose={onClose}>
      <View style={styles.overlay}>
        <ThemedView style={[styles.modal, { borderColor: theme.backgroundSelected }, contentStyle]}>
          <View style={styles.header}>
            {title ? <ThemedText type="subtitle" style={styles.title}>{title}</ThemedText> : null}
            {subtitle ? <ThemedText type="small" themeColor="textSecondary">{subtitle}</ThemedText> : null}
          </View>
          <View style={styles.body}>{children}</View>
          <Pressable onPress={onClose} style={({ pressed }) => [styles.closeButton, pressed && styles.closeButtonPressed]}>
            <ThemedText type="smallBold">Close</ThemedText>
          </Pressable>
        </ThemedView>
      </View>
    </Modal>
  );
}

const styles = StyleSheet.create({
  overlay: {
    flex: 1,
    backgroundColor: 'rgba(0, 0, 0, 0.35)',
    justifyContent: 'center',
    alignItems: 'center',
    padding: Spacing.four,
  },
  modal: {
    width: '100%',
    maxWidth: 500,
    borderRadius: 24,
    padding: Spacing.four,
  },
  header: {
    marginBottom: Spacing.three,
  },
  title: {
    marginBottom: Spacing.one,
  },
  body: {
    marginBottom: Spacing.three,
  },
  closeButton: {
    alignSelf: 'flex-end',
    paddingVertical: Spacing.one,
    paddingHorizontal: Spacing.three,
  },
  closeButtonPressed: {
    opacity: 0.7,
  },
});
