import React, { useState, useEffect } from 'react';
import { View, Text, StyleSheet, Image, ScrollView, ActivityIndicator, Alert, Button } from 'react-native';
import api from '../services/api';

const ProductDetailScreen = ({ route }) => {
  const { productId } = route.params;
  const [product, setProduct] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchProduct = async () => {
      try {
        setLoading(true);
        const response = await api.get(`/products/${productId}`);
        setProduct(response.data);
      } catch (error) {
        Alert.alert('Error', 'Failed to fetch product details.');
        console.error('Fetch product detail error:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchProduct();
  }, [productId]);

  if (loading) {
    return (
      <View style={styles.centered}>
        <ActivityIndicator size="large" />
      </View>
    );
  }

  if (!product) {
    return (
      <View style={styles.centered}>
        <Text>Product not found.</Text>
      </View>
    );
  }

  const imageUrl = product.images && product.images.length > 0 ? product.images[0] : 'https://via.placeholder.com/300';

  return (
    <ScrollView style={styles.container}>
      <Image source={{ uri: imageUrl }} style={styles.image} />
      <View style={styles.detailsContainer}>
        <Text style={styles.name}>{product.name}</Text>
        <Text style={styles.price}>${product.price} / {product.unit}</Text>
        <Text style={styles.description}>{product.description}</Text>
        <View style={styles.separator} />
        <Text style={styles.farmTitle}>Sold by:</Text>
        <Text style={styles.farmName}>{product.owner?.farmName || product.owner?.name}</Text>
        <Button title="Add to Cart (Not Implemented)" onPress={() => {}} />
      </View>
    </ScrollView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  centered: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
  image: {
    width: '100%',
    height: 300,
  },
  detailsContainer: {
    padding: 20,
  },
  name: {
    fontSize: 24,
    fontWeight: 'bold',
    marginBottom: 8,
  },
  price: {
    fontSize: 20,
    color: 'green',
    marginBottom: 16,
  },
  description: {
    fontSize: 16,
    lineHeight: 24,
  },
  separator: {
      height: 1,
      backgroundColor: '#e0e0e0',
      marginVertical: 20,
  },
  farmTitle: {
      fontSize: 18,
      fontWeight: 'bold',
      marginBottom: 4,
  },
  farmName: {
      fontSize: 16,
      color: '#555',
      marginBottom: 20,
  }
});

export default ProductDetailScreen;
