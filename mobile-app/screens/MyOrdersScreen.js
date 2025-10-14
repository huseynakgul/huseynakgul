import React from 'react';
import { View, Text, StyleSheet } from 'react-native';

const MyOrdersScreen = () => {
  return (
    <View style={styles.container}>
      <Text style={styles.text}>My Orders Screen</Text>
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, justifyContent: 'center', alignItems: 'center' },
  text: { fontSize: 20 },
});

export default MyOrdersScreen;
