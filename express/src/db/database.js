// SQLite connection, table creation, and admin seed user.
//
// PostgreSQL users: read the setup notes at the top of src/models/userModel.js.
// The table below is the SQLite version of the users table.

const fs = require("node:fs");
const path = require("node:path");
const Database = require("better-sqlite3");
const config = require("../config");
const { hashPasswordSync } = require("../utils/password");

if (config.databasePath !== ":memory:") {
  fs.mkdirSync(path.dirname(config.databasePath), { recursive: true });
}

const db = new Database(config.databasePath);

db.exec(`
  CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'user' CHECK (role IN ('user', 'admin')),
    created_at TEXT NOT NULL
  )
`);

function seedAdminUser() {
  const existing = db.prepare("SELECT id FROM users WHERE email = ?").get(config.adminEmail);
  if (existing) return;

  db.prepare(
    "INSERT INTO users (name, email, password_hash, role, created_at) VALUES (?, ?, ?, ?, ?)"
  ).run(
    config.adminName,
    config.adminEmail,
    hashPasswordSync(config.adminPassword),
    "admin",
    new Date().toISOString()
  );
}

seedAdminUser();

module.exports = db;
