// BASIC USER MODEL
// -----------------------------------------------------------------------------
// This file is already complete for SQLite. Controllers should call these
// functions instead of writing SQL directly.
//
// Returned user row fields:
//   id (number), name, email, password_hash, role ("user" | "admin"), created_at
//
// Never send password_hash in an API response. Use views/userView.js for output.
// -----------------------------------------------------------------------------
//
// IF YOU WANT TO USE POSTGRESQL INSTEAD OF SQLITE:
//
// 1. Install the driver:
//      cd express
//      npm install pg
//
// 2. Add your connection string to express/.env:
//      DATABASE_URL=postgresql://USER:PASSWORD@HOST:5432/DATABASE_NAME
//    (For a hosted database such as Render Postgres or Neon, copy the connection
//    string from that dashboard. Keep ssl enabled for hosted databases.)
//
// 3. Replace src/db/database.js with a pg Pool, for example:
//      const { Pool } = require("pg");
//      const pool = new Pool({
//        connectionString: process.env.DATABASE_URL,
//        ssl: process.env.NODE_ENV === "production" ? { rejectUnauthorized: false } : false,
//      });
//      module.exports = pool;
//
// 4. Create the table once (using psql, a migration, or an init function):
//      CREATE TABLE IF NOT EXISTS users (
//        id SERIAL PRIMARY KEY,
//        name TEXT NOT NULL,
//        email TEXT NOT NULL UNIQUE,
//        password_hash TEXT NOT NULL,
//        role TEXT NOT NULL DEFAULT 'user' CHECK (role IN ('user', 'admin')),
//        created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
//      );
//    Then seed the admin user in the same way as database.js does.
//
// 5. In this file, change db.prepare(...).get/run/all to await db.query(...), use
//    $1, $2 placeholders instead of ?, and add "RETURNING *" to the INSERT.
//    Example:
//      async function findByEmail(email) {
//        const result = await db.query("SELECT * FROM users WHERE email = $1", [email]);
//        return result.rows[0] || null;
//      }
//
// 6. Make every function async and add await where you call it in controllers.
//
// Note: the provided tests use SQLite. If you switch the app to PostgreSQL,
// keep SQLite for tests or update tests/helpers.js to use a test database.
// -----------------------------------------------------------------------------

const db = require("../db/database");

function findById(id) {
  const row = db.prepare("SELECT * FROM users WHERE id = ?").get(id);
  return row || null;
}

function findByEmail(email) {
  const row = db.prepare("SELECT * FROM users WHERE email = ?").get(email);
  return row || null;
}

function create({ name, email, passwordHash, role = "user" }) {
  const result = db
    .prepare("INSERT INTO users (name, email, password_hash, role, created_at) VALUES (?, ?, ?, ?, ?)")
    .run(name, email, passwordHash, role, new Date().toISOString());

  return findById(Number(result.lastInsertRowid));
}

function listAll() {
  return db.prepare("SELECT * FROM users ORDER BY id ASC").all();
}

module.exports = { findById, findByEmail, create, listAll };
