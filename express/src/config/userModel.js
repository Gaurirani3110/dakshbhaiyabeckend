// MongoDB user model. Controllers use these functions instead of raw queries.
// Documents contain id, name, email, password_hash, role, and created_at.
// Use views/userView.js for API output; never return password_hash.

const { getCollection } = require("./database");

async function findById(id) {
  const users = await getCollection();
  return users.findOne({ id: Number(id) });
}

async function findByEmail(email) {
  const users = await getCollection();
  return users.findOne({ email });
}

async function create({ name, email, passwordHash, role = "user" }) {
  const users = await getCollection();
  const last = await users.find({}).sort({ id: -1 }).limit(1).next();
  const id = last ? Number(last.id) + 1 : 1;

  await users.insertOne({
    id,
    name,
    email,
    password_hash: passwordHash,
    role,
    created_at: new Date().toISOString(),
  });

  return findById(id);
}

async function listAll() {
  const users = await getCollection();
  return users.find({}).sort({ id: 1 }).toArray();
}

module.exports = { findById, findByEmail, create, listAll };
