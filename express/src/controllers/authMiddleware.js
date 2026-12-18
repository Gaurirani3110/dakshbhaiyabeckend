// Auth middleware. Read README.md for the API contract.

const User = require("../config/userModel");
const { verifyToken } = require("../fixed/token");

async function authenticate(req, res, next) {
  try {
    // TODO: read Authorization header ("Bearer <token>")
    // TODO: verify token with verifyToken(token)
    // TODO: load user from DB with User.findById(payload.sub)
    // TODO: if missing/invalid return res.status(401).json({ error: "..." })
    // req.user = user;
    // return next();

    return res.status(501).json({ error: "Not implemented: authenticate" });
  } catch (err) {
    // Invalid/expired token should return 401, not 500.
    return res.status(401).json({ error: "Invalid or expired token" });
  }
}

function requireAdmin(req, res, next) {
  // TODO: if req.user.role is "admin" call next()
  // TODO: otherwise return res.status(403).json({ error: "Admin access required" })

  return res.status(501).json({ error: "Not implemented: requireAdmin" });
}

module.exports = { authenticate, requireAdmin };

