const express = require('express');
const router = express.Router();
const {
  getProducts,
  getProductById,
  createProduct,
  updateProduct,
  deleteProduct,
} = require('../controllers/productController');
const { authorize } = require('../middleware/auth');

// @route   GET api/products
// @desc    Get all products
// @access  Public
router.get('/', getProducts);

// @route   GET api/products/:id
// @desc    Get product by ID
// @access  Public
router.get('/:id', getProductById);

// @route   POST api/products
// @desc    Create a product
// @access  Private (Farmer)
router.post('/', authorize('farmer'), createProduct);

// @route   PUT api/products/:id
// @desc    Update a product
// @access  Private (Farmer)
router.put('/:id', authorize('farmer'), updateProduct);

// @route   DELETE api/products/:id
// @desc    Delete a product
// @access  Private (Farmer)
router.delete('/:id', authorize('farmer'), deleteProduct);

module.exports = router;
