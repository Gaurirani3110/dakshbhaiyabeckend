// Admin controller. Read README.md for the API contract.

const User = require("../config/userModel");
const userView = require("../views/userView");

// GET /api/admin/users (authenticate + requireAdmin run first)
async function listUsers(req, res, next) {
  try {
    // TODO: load User.listAll() and return the public user list with status 200.
    return res.status(501).json({ error: "Not implemented: listUsers" });
  } catch (err) {
    next(err);
  }
}

module.exports = { listUsers };

