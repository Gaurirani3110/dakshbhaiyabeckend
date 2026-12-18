// Auth controllers. Complete each TODO using the supplied model and helpers.

const User = require("../config/userModel");
const userView = require("../views/userView");
const { hashPassword, verifyPassword } = require("../fixed/password");
const { signToken } = require("../fixed/token");

// POST /api/auth/register
async function register(req, res, next) {
  try {
    const body = req.body || {};
    // TODO: normalize and validate name, email, and password; return 422 on invalid input.
    // TODO: check User.findByEmail(email); return 409 for an existing account.
    // TODO: create a user with hashPassword(password) and role "user".
    // TODO: return 201 with { user: userView.presentUser(user) }.
    return res.status(501).json({ error: "Not implemented: register" });
  } catch (err) {
    next(err);
  }
}

// POST /api/auth/login
async function login(req, res, next) {
  try {
    const body = req.body || {};
    // TODO: validate credentials, find the user, and check verifyPassword.
    // TODO: return 401 for either unknown email or wrong password.
    // TODO: return 200 with { token: signToken(user), user: userView.presentUser(user) }.
    return res.status(501).json({ error: "Not implemented: login" });
  } catch (err) {
    next(err);
  }
}

// GET /api/auth/me  (authenticate middleware runs first)
async function me(req, res, next) {
  try {
    // TODO: return 200 with the public view of req.user.
    return res.status(501).json({ error: "Not implemented: me" });
  } catch (err) {
    next(err);
  }
}

module.exports = { register, login, me };

