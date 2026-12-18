// CONTROLLER LAYER (auth)
// Stubs only. Replace the 501 responses with the real logic.
//
// Read the API contract in README.md before you start. The tests in
// tests/register.test.js, tests/login.test.js, and tests/me.test.js show
// the exact behavior that is expected.

const User = require("../models/userModel");
const userView = require("../views/userView");
const { hashPassword, verifyPassword } = require("../utils/password");
const { signToken } = require("../utils/token");

// POST /api/auth/register
async function register(req, res) {
  // Steps:
  // 1. Read name, email, password from req.body || {}. Ignore req.body.role.
  // 2. Check that all three are strings. Trim name and email, lowercase email.
  // 3. Validate (return 422 { error } if any rule fails):
  //      name: 2 to 80 characters after trim
  //      email: simple format like name@example.com, at most 254 characters
  //      password: 8 to 72 characters (do not trim it)
  // 4. If User.findByEmail(email) already exists, return 409 { error }.
  // 5. Hash the password with hashPassword, then User.create({ name, email, passwordHash, role: "user" }).
  // 6. Return 201 with { user: userView.presentUser(user) }.
  return res.status(501).json({ error: "Not implemented: register" });
}

// POST /api/auth/login
async function login(req, res) {
  // Steps:
  // 1. Read email and password from req.body || {}.
  // 2. If either is missing or is not a string, return 422 { error }.
  // 3. Trim and lowercase the email. Do not trim the password.
  // 4. Find the user by email. If there is no user, return 401 { error }.
  // 5. Compare the password with verifyPassword. If it is wrong, return 401 { error }.
  //    Use the SAME error message for "no user" and "wrong password".
  // 6. Return 200 with { token: signToken(user), user: userView.presentUser(user) }.
  return res.status(501).json({ error: "Not implemented: login" });
}

// GET /api/auth/me  (the authenticate middleware runs before this function)
async function me(req, res) {
  // Steps:
  // 1. authenticate puts the database user row on req.user.
  // 2. Return 200 with { user: userView.presentUser(req.user) }.
  return res.status(501).json({ error: "Not implemented: me" });
}

module.exports = { register, login, me };
