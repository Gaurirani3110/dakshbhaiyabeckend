// Reads environment variables from express/.env (if present) and process.env.
// Tests set their own values before loading the app, so .env is skipped there.

const fs = require("node:fs");
const path = require("node:path");

const BASE_DIR = path.resolve(__dirname, "../..");

if (process.env.NODE_ENV !== "test") {
  const envPath = path.join(BASE_DIR, ".env");
  if (fs.existsSync(envPath)) {
    process.loadEnvFile(envPath);
  }
}

function toInt(value, fallback) {
  const parsed = Number.parseInt(value, 10);
  return Number.isFinite(parsed) ? parsed : fallback;
}

const config = {
  port: toInt(process.env.PORT, 3000),
  nodeEnv: process.env.NODE_ENV || "development",
  // Local MongoDB is the default. Tests set their own MONGODB_DB name.
  databaseUrl: process.env.MONGODB_URI || "mongodb://localhost:27017",
  databaseName: process.env.MONGODB_DB || "ujjwalit_auth",
  jwtSecret: process.env.JWT_SECRET || "dev-only-change-me",
  jwtExpiresInSeconds: toInt(process.env.JWT_EXPIRES_IN_SECONDS, 3600),
  adminName: (process.env.ADMIN_NAME || "Admin User").trim(),
  adminEmail: (process.env.ADMIN_EMAIL || "admin@example.com").trim().toLowerCase(),
  adminPassword: process.env.ADMIN_PASSWORD || "Admin@12345",
};

module.exports = config;
