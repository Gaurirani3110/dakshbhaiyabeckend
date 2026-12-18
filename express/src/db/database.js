// MongoDB connection, users collection, index, and admin seed user.
//
// The local defaults are MONGODB_URI=mongodb://localhost:27017 and
// MONGODB_DB=ujjwalit_auth (see .env.example). PostgreSQL is only a commented
// config example for later practice; this starter does not need a second DB.
//
// connect() is lazy: the first database call connects, creates the unique
// email index, and seeds the admin user. Tests set a different MONGODB_DB name
// per process, so test runs do not touch the local app database.

const { MongoClient } = require("mongodb");
const config = require("../config");
const { hashPasswordSync } = require("../utils/password");

let connectionPromise = null;

async function start() {
  const client = new MongoClient(config.databaseUrl);
  await client.connect();
  const database = client.db(config.databaseName);
  const users = database.collection("users");

  // One account per email address.
  await users.createIndex({ email: 1 }, { unique: true });

  const existingAdmin = await users.findOne({ email: config.adminEmail });
  if (!existingAdmin) {
    const last = await users.find({}).sort({ id: -1 }).limit(1).next();
    await users.insertOne({
      id: last ? Number(last.id) + 1 : 1,
      name: config.adminName,
      email: config.adminEmail,
      password_hash: hashPasswordSync(config.adminPassword),
      role: "admin",
      created_at: new Date().toISOString(),
    });
  }

  return { client, users };
}

function connect() {
  if (!connectionPromise) {
    connectionPromise = start().catch((error) => {
      connectionPromise = null; // allow a retry after MongoDB starts
      throw error;
    });
  }
  return connectionPromise;
}

// Models call this to get the collection. Await it: the first call connects.
async function getCollection() {
  return (await connect()).users;
}

// Used by the test helpers to remove the temporary test database at the end.
async function dropDatabase() {
  if (!connectionPromise) return;
  const { client } = await connectionPromise;
  await client.db(config.databaseName).dropDatabase();
  await client.close();
  connectionPromise = null;
}

module.exports = { connect, getCollection, dropDatabase };
