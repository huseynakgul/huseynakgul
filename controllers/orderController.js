const Order = require('../models/Order');
const Product = require('../models/Product');
const User = require('../models/User');

// @desc    Create a new order
// @route   POST /api/orders
// @access  Private (Consumer only)
const createOrder = async (req, res) => {
  const { items, shippingAddress } = req.body; // items: [{ product: productId, quantity: number }]

  try {
    if (!items || items.length === 0) {
      return res.status(400).json({ message: 'No order items' });
    }

    // For simplicity, this assumes all items in a single order come from the same farmer.
    // A more complex app might require a shopping cart system that groups items by farmer.
    const firstProduct = await Product.findById(items[0].product);
    if (!firstProduct) {
      return res.status(404).json({ message: 'Product not found' });
    }
    const farmerId = firstProduct.owner;

    let totalPrice = 0;
    const orderItems = [];

    // Use a for...of loop to handle async operations correctly inside the loop
    for (const item of items) {
      const product = await Product.findById(item.product);
      if (!product) {
        return res.status(404).json({ message: `Product with ID ${item.product} not found` });
      }

      // Check if all products belong to the same farmer
      if (product.owner.toString() !== farmerId.toString()) {
          return res.status(400).json({ message: 'All items in an order must be from the same farmer.' });
      }

      const price = product.price * item.quantity;
      totalPrice += price;
      orderItems.push({
        product: item.product,
        quantity: item.quantity,
        price: product.price, // Store price at the time of purchase
      });

      // Optional: Decrement stock
      product.stock -= item.quantity;
      await product.save();
    }

    const order = new Order({
      buyer: req.user.id,
      farmer: farmerId,
      items: orderItems,
      totalPrice,
      shippingAddress,
    });

    const createdOrder = await order.save();
    res.status(201).json(createdOrder);

  } catch (err) {
    console.error(err.message);
    res.status(500).send('Server Error');
  }
};

// @desc    Get logged in user's orders
// @route   GET /api/orders/my-orders
// @access  Private
const getMyOrders = async (req, res) => {
  try {
    let orders;
    if (req.user.role === 'consumer') {
      orders = await Order.find({ buyer: req.user.id }).populate('farmer', 'farmName name').populate('items.product', 'name images');
    } else { // 'farmer'
      orders = await Order.find({ farmer: req.user.id }).populate('buyer', 'name email').populate('items.product', 'name images');
    }
    res.json(orders);
  } catch (err) {
    console.error(err.message);
    res.status(500).send('Server Error');
  }
};

// @desc    Update order status
// @route   PUT /api/orders/:id/status
// @access  Private (Farmer only)
const updateOrderStatus = async (req, res) => {
    const { status } = req.body;

    try {
        const order = await Order.findById(req.params.id);

        if (!order) {
            return res.status(404).json({ message: 'Order not found' });
        }

        // Make sure the logged-in user is the farmer for this order
        if (order.farmer.toString() !== req.user.id) {
            return res.status(401).json({ message: 'User not authorized to update this order' });
        }

        order.status = status;
        await order.save();

        res.json(order);
    } catch (err) {
        console.error(err.message);
        res.status(500).send('Server Error');
    }
};


module.exports = {
  createOrder,
  getMyOrders,
  updateOrderStatus,
};
