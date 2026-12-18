// BASIC USER MODEL
// -----------------------------------------------------------------------------
// This file is already complete. Controllers should call these functions
// instead of writing database queries directly.
//
// Database: MongoDB by default (MONGODB_URI / MONGODB_DB in .env.example).
// The local collection is "users". Documents use these fields:
//   id (number), name, email, password_hash, role ("user" | "admin"), created_at
//
// Never send password_hash in an API response. Use views/userView.js for output.
// -----------------------------------------------------------------------------
//
// OPTIONAL: POSTGRESQL (commented out in .env.example, only for later practice)
//
// 1. Install the driver:  cd express && npm install pg
// 2. Uncomment DATABASE_URL in .env:
//      DATABASE_URL=postgresql://USER:PASSWORD@HOST:5432/DATABASE_NAME
//    (For a hosted database such as Render Postgres or Neon, copy the
//    connection string from that dashboard and keep ssl enabled.)
// 3. Replace src/db/database.js with a pg Pool:
//      const { Pool } = require("pg");
//      const pool = new Pool({
//        connectionString: process.env.DATABASE_URL,
//        ssl: process.env.NODE_ENV === "production" ? { rejectUnauthorized: false } : false,
//      });
// 4. Create the table once (psql, a migration, or an init function):
//      CREATE TABLE IF NOT EXISTS users (
//        id SERIAL PRIMARY KEY,
//        name TEXT NOT NULL,
//        email TEXT NOT NULL UNIQUE,
//        password_hash TEXT NOT NULL,
//        role TEXT NOT NULL DEFAULT 'user' CHECK (role IN ('user', 'admin')),
//        created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
//      );
//    Then seed the admin user the same way database.js does.
// 5. In this file, use pool.query(...) with $1, $2 placeholders, and add
//    "RETURNING *" to the INSERT. Keep the same public user shape.
//
// The provided tests use the local MongoDB test database set in
// tests/helpers.js. If you switch the app to PostgreSQL, keep the tests
// pointing at MongoDB or update tests/helpers.js yourself.
// -----------------------------------------------------------------------------

const { getCollection } = require("../db/database");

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
