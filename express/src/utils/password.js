// Password hashing helpers. These are already complete. Use them in your controller.

const bcrypt = require("bcryptjs");

const SALT_ROUNDS = 10;

async function hashPassword(plainPassword) {
  return bcrypt.hash(plainPassword, SALT_ROUNDS);
}

async function verifyPassword(plainPassword, passwordHash) {
  if (!passwordHash) return false;
  return bcrypt.compare(plainPassword, passwordHash);
}

// Used only when the admin user is seeded at startup.
function hashPasswordSync(plainPassword) {
  return bcrypt.hashSync(plainPassword, SALT_ROUNDS);
}

module.exports = { hashPassword, verifyPassword, hashPasswordSync };
