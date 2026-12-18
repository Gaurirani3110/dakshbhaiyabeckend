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

// One account per email address. If old data has duplicates, keep the first
// one per email so the index can still be created.
async function ensureUniqueEmailIndex(users) {
  try {
    await users.createIndex({ email: 1 }, { unique: true });
  } catch (error) {
    if (error.code !== 11000) throw error;
    const groups = await users
      .aggregate([
        { $sort: { id: 1 } },
        { $group: { _id: "$email", ids: { $push: "$_id" } } },
        { $match: { "ids.1": { $exists: true } } },
      ])
      .toArray();
    for (const group of groups) {
      await users.deleteMany({ _id: { $in: group.ids.slice(1) } });
    }
    await users.createIndex({ email: 1 }, { unique: true });
  }
}

// Upsert avoids a duplicate admin when two servers start at the same time.
async function seedAdminUser(users) {
  const last = await users.find({}).sort({ id: -1 }).limit(1).next();
  try {
    await users.updateOne(
      { email: config.adminEmail },
      {
        $setOnInsert: {
          id: last ? Number(last.id) + 1 : 1,
          name: config.adminName,
          email: config.adminEmail,
          password_hash: hashPasswordSync(config.adminPassword),
          role: "admin",
          created_at: new Date().toISOString(),
        },
      },
      { upsert: true }
    );
  } catch (error) {
    // Another process seeded the same admin first. That is fine.
    if (error.code !== 11000) throw error;
  }
}

async function start() {
  const client = new MongoClient(config.databaseUrl);
  await client.connect();
  const database = client.db(config.databaseName);
  const users = database.collection("users");

  await ensureUniqueEmailIndex(users);
  await seedAdminUser(users);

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
