import React, { useState, useContext } from 'react';
import { View, Text, TextInput, Button, StyleSheet, Alert, Switch, ScrollView } from 'react-native';
import { AuthContext } from '../context/AuthContext';

const RegisterScreen = ({ navigation }) => {
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [role, setRole] = useState('consumer'); // 'consumer' or 'farmer'

  const [farmName, setFarmName] = useState('');
  const [farmBio, setFarmBio] = useState('');
  const authContext = useContext(AuthContext);

  const handleRegister = async () => {
    if (!name || !email || !password) {
      Alert.alert('Error', 'Please fill in all required fields.');
      return;
    }

    const userData = {
      name,
      email,
      password,
      role,
      ...(role === 'farmer' && { farmName, farmBio }),
    };

    try {
      // Use the register function from the context
      await authContext.register(userData);
      // The AppNavigator will automatically switch to the MainApp stack
    } catch (error) {
      const message = error.response?.data?.message || 'Registration failed. Please try again.';
      Alert.alert('Registration Error', message);
      console.error('Registration error:', error.response?.data || error.message);
    }
  };

  return (
    <ScrollView contentContainerStyle={styles.container}>
      <Text style={styles.title}>Register</Text>
      <TextInput
        style={styles.input}
        placeholder="Full Name"
        value={name}
        onChangeText={setName}
      />
      <TextInput
        style={styles.input}
        placeholder="Email"
        value={email}
        onChangeText={setEmail}
        keyboardType="email-address"
        autoCapitalize="none"
      />
      <TextInput
        style={styles.input}
        placeholder="Password"
        value={password}
        onChangeText={setPassword}
        secureTextEntry
      />

      <View style={styles.roleContainer}>
        <Text>Consumer</Text>
        <Switch
          trackColor={{ false: "#767577", true: "#81b0ff" }}
          thumbColor={role === 'farmer' ? "#f5dd4b" : "#f4f3f4"}
          onValueChange={() => setRole(prev => prev === 'consumer' ? 'farmer' : 'consumer')}
          value={role === 'farmer'}
        />
        <Text>Farmer</Text>
      </View>

      {role === 'farmer' && (
        <>
          <Text style={styles.subtitle}>Farmer Information (Optional)</Text>
          <TextInput
            style={styles.input}
            placeholder="Farm Name"
            value={farmName}
            onChangeText={setFarmName}
          />
          <TextInput
            style={styles.input}
            placeholder="Farm Bio"
            value={farmBio}
            onChangeText={setFarmBio}
          />
        </>
      )}

      <Button title="Register" onPress={handleRegister} />
      <Button
        title="Already have an account? Login"
        onPress={() => navigation.navigate('Login')}
      />
    </ScrollView>
  );
};

const styles = StyleSheet.create({
  container: {
    justifyContent: 'center',
    padding: 20,
  },
  title: {
    fontSize: 24,
    fontWeight: 'bold',
    marginBottom: 20,
    textAlign: 'center',
  },
  subtitle: {
    fontSize: 18,
    marginTop: 15,
    marginBottom: 10,
    textAlign: 'center',
    color: 'gray',
  },
  input: {
    height: 40,
    borderColor: 'gray',
    borderWidth: 1,
    marginBottom: 12,
    paddingHorizontal: 8,
  },
  roleContainer: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'center',
    marginVertical: 20,
  },
});

export default RegisterScreen;
