import React from 'react';
import { Image, StyleSheet, type ImageStyle, type ViewStyle } from 'react-native';
import { ThemedView } from '@/components/themed-view';
import { ThemedText } from '@/components/themed-text';
import { Spacing } from '@/constants/theme';

interface AppAvatarProps {
  imageUri?: string;
  initials?: string;
  size?: number;
  containerStyle?: ViewStyle;
  imageStyle?: ImageStyle;
}

export function AppAvatar({ imageUri, initials, size = 56, containerStyle, imageStyle }: AppAvatarProps) {
  const avatarSize = { width: size, height: size, borderRadius: size / 2 };

  return (
    <ThemedView style={[styles.container, avatarSize, containerStyle]}>
      {imageUri ? (
        <Image source={{ uri: imageUri }} style={[styles.image, avatarSize, imageStyle]} />
      ) : (
        <ThemedText type="smallBold" style={styles.initials}>{initials ?? 'AG'}</ThemedText>
      )}
    </ThemedView>
  );
}

const styles = StyleSheet.create({
  container: {
    justifyContent: 'center',
    alignItems: 'center',
    overflow: 'hidden',
    borderWidth: 1,
    borderColor: 'rgba(0,0,0,0.08)',
  },
  image: {
    resizeMode: 'cover',
  },
  initials: {
    fontSize: 18,
    lineHeight: 24,
  },
});
