// MIDDLEWARE LAYER (authentication and authorization guards)
// Stubs only. Replace the 501 responses with the real logic.

const User = require("../models/userModel");
const { verifyToken } = require("../utils/token");

function authenticate(req, res, next) {
  // Steps:
  // 1. Read req.headers.authorization.
  // 2. It must look like "Bearer <token>" with a non-empty token.
  //    If it is missing or malformed, return 401 { error }.
  // 3. Call verifyToken(token) inside try/catch. On any error, return 401 { error }.
  // 4. Read the user id from payload.sub. Find the user with User.findById(id).
  //    If the user does not exist, return 401 { error }.
  // 5. Attach the database user row: req.user = user.
  //    Then call next().
  //
  // Important: load the role from the database. Do not trust payload.role.
  return res.status(501).json({ error: "Not implemented: authenticate" });
}

function requireAdmin(req, res, next) {
  // Steps:
  // 1. This runs after authenticate, so req.user exists.
  // 2. If req.user.role is "admin", call next().
  // 3. Otherwise return 403 { error }.
  return res.status(501).json({ error: "Not implemented: requireAdmin" });
}

module.exports = { authenticate, requireAdmin };
