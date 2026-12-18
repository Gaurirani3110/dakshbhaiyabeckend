// Auth controllers. Read README.md for the API contract.

const User = require("../models/userModel");
const userView = require("../views/userView");
const { hashPassword, verifyPassword } = require("../utils/password");
const { signToken } = require("../utils/token");

// POST /api/auth/register
async function register(req, res, next) {
  try {
    const body = req.body || {};
    // TODO: read name, email, password from body (ignore role)
    // TODO: validate input; if invalid return res.status(422).json({ error: "..." })
    // TODO: if email already exists (User.findByEmail) return res.status(409).json({ error: "..." })
    // TODO: create the user (hashPassword + User.create, role must be "user")
    // return res.status(201).json({ user: userView.presentUser(user) });

    return res.status(501).json({ error: "Not implemented: register" });
  } catch (err) {
    next(err);
  }
}

// POST /api/auth/login
async function login(req, res, next) {
  try {
    const body = req.body || {};
    // TODO: read email, password from body
    // TODO: validate input; if invalid return res.status(422).json({ error: "..." })
    // TODO: find user by email and check password with verifyPassword
    // TODO: if missing/wrong return res.status(401).json({ error: "Invalid email or password" })
    // return res.status(200).json({ token: signToken(user), user: userView.presentUser(user) });

    return res.status(501).json({ error: "Not implemented: login" });
  } catch (err) {
    next(err);
  }
}

// GET /api/auth/me  (authenticate middleware runs first)
async function me(req, res, next) {
  try {
    // req.user is set by authenticate middleware
    // return res.status(200).json({ user: userView.presentUser(req.user) });

    return res.status(501).json({ error: "Not implemented: me" });
  } catch (err) {
    next(err);
  }
}

module.exports = { register, login, me };

