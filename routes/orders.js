const express = require('express');
const router = express.Router();
const {
  createOrder,
  getMyOrders,
  updateOrderStatus,
} = require('../controllers/orderController');
const { auth, authorize } = require('../middleware/auth');

// @route   POST api/orders
// @desc    Create a new order
// @access  Private (Consumer)
router.post('/', authorize('consumer'), createOrder);

// @route   GET api/orders/my-orders
// @desc    Get logged in user's orders
// @access  Private
router.get('/my-orders', auth, getMyOrders);

// @route   PUT api/orders/:id/status
// @desc    Update order status
// @access  Private (Farmer)
router.put('/:id/status', authorize('farmer'), updateOrderStatus);


module.exports = router;
