// CONTROLLER LAYER (admin)
// Stubs only. Replace the 501 response with the real logic.

const User = require("../models/userModel");
const userView = require("../views/userView");

// GET /api/admin/users
// The authenticate and requireAdmin middleware run before this function.
async function listUsers(req, res) {
  // Steps:
  // 1. Load every user with User.listAll() (already sorted by id ascending).
  // 2. Return 200 with userView.presentUserList(users).
  return res.status(501).json({ error: "Not implemented: listUsers" });
}

module.exports = { listUsers };
