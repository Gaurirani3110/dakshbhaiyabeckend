// Auth middleware. Read README.md for the API contract.

const User = require("../config/userModel");
const { verifyToken } = require("../fixed/token");

async function authenticate(req, res, next) {
  try {
    // TODO: read a Bearer token, verifyToken, then load its user with User.findById.
    // TODO: return 401 for missing/invalid tokens or missing users.
    // TODO: attach the user to req.user and call next().
    return res.status(501).json({ error: "Not implemented: authenticate" });
  } catch (err) {
    // Invalid/expired token should return 401, not 500.
    return res.status(401).json({ error: "Invalid or expired token" });
  }
}

function requireAdmin(req, res, next) {
  // TODO: call next() for an admin; otherwise return 403.
  return res.status(501).json({ error: "Not implemented: requireAdmin" });
}

module.exports = { authenticate, requireAdmin };

