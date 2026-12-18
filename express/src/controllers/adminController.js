// Admin controller. Read README.md for the API contract.

const User = require("../config/userModel");
const userView = require("../views/userView");

// GET /api/admin/users (authenticate + requireAdmin run first)
async function listUsers(req, res, next) {
  try {
    // TODO: load users with User.listAll()
    // return res.status(200).json(userView.presentUserList(users));

    return res.status(501).json({ error: "Not implemented: listUsers" });
  } catch (err) {
    next(err);
  }
}

module.exports = { listUsers };

