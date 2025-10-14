const jwt = require('jsonwebtoken');

function auth(req, res, next) {
  // Get token from header
  const token = req.header('x-auth-token');

  // Check if not token
  if (!token) {
    return res.status(401).json({ message: 'No token, authorization denied' });
  }

  // Verify token
  try {
    const decoded = jwt.verify(token, process.env.JWT_SECRET || 'aVerySecretKey');
    req.user = decoded.user;
    next();
  } catch (err) {
    res.status(401).json({ message: 'Token is not valid' });
  }
}

// Middleware to check for a specific role
function authorize(roles = []) {
  // roles param can be a single role string (e.g., 'farmer')
  // or an array of roles (e.g., ['farmer', 'admin'])
  if (typeof roles === 'string') {
    roles = [roles];
  }

  return [
    // First, authenticate the user
    auth,
    // Then, check for the role
    (req, res, next) => {
      if (roles.length && !roles.includes(req.user.role)) {
        // User's role is not authorized
        return res.status(403).json({ message: 'Forbidden: You do not have the required role.' });
      }
      next();
    }
  ];
}


module.exports = {
  auth,
  authorize,
};
