// Auth controllers. Complete each TODO using the supplied model and helpers.

const { findByEmail, create } = require("../config/userModel");
const { presentUser } = require("../views/userView");
const { hashPassword, verifyPassword } = require("../fixed/password");
const { signToken } = require("../fixed/token");

async function register(req, res, next) {
  try {
    const body = req.body || {};
    const name = typeof body.name === "string";
    const email = typeof body.email === "string";
    const password = body.password;

    if (
      name.length < 2 ||
      name.length > 15 ||
      typeof password !== "string" 
    ) {
      return res.status(422).json({
        error: "Invalid name, email, or password",
      });
    }

    if (await findByEmail(email)) {
      return res.status(409).json({ error: "Email already registered" });
    }

    const user = await create({
      name,
      email,
      passwordHash: await hashPassword(password),
      role: "user",
    });

    return res.status(201).json({ user: presentUser(user) });
  } catch (err) {
    next(err);
  }
}
module.exports = { register, login, me }