// Simple smoke test for a RUNNING auth API (Express or FastAPI).
// No extra packages: uses the fetch built into Node 20+.
//
// Usage from the repository root:
//   node scripts/smoke-test.js http://localhost:3000      (Express)
//   node scripts/smoke-test.js http://localhost:8000      (FastAPI)
//
// Optional, only if you changed the admin values in .env:
//   node scripts/smoke-test.js http://localhost:3000 --admin-email=me@example.com --admin-password=MyPassword
//
// It tries every route once and prints PASS or FAIL. It uses a random email,
// so you can run it as many times as you like. Do not run it against production.

const args = process.argv.slice(2);
const baseUrl = (args.find((value) => !value.startsWith("--")) || "http://localhost:3000").replace(/\/$/, "");

function flag(name, fallback) {
  const prefix = `--${name}=`;
  const found = args.find((value) => value.startsWith(prefix));
  return found ? found.slice(prefix.length) : fallback;
}

const adminEmail = flag("admin-email", process.env.ADMIN_EMAIL || "admin@example.com");
const adminPassword = flag("admin-password", process.env.ADMIN_PASSWORD || "Admin@12345");
const email = `smoke.${Date.now()}@example.com`;
const password = "Passw0rd!";

let passed = 0;
let total = 0;

// Sends one JSON request and returns { status, body } even for error responses.
async function call(method, path, body = null, token = null) {
  const headers = { "Content-Type": "application/json" };
  if (token) headers.Authorization = `Bearer ${token}`;

  const response = await fetch(`${baseUrl}${path}`, {
    method,
    headers,
    body: body === null ? undefined : JSON.stringify(body),
  });
  const text = await response.text();
  let parsed = {};
  try {
    parsed = text ? JSON.parse(text) : {};
  } catch {
    parsed = { raw: text };
  }
  return { status: response.status, body: parsed };
}

function check(name, ok, detail) {
  total += 1;
  if (ok) passed += 1;
  console.log(`${ok ? "PASS" : "FAIL"}  ${name}${ok ? "" : `  -> ${detail}`}`);
}

async function main() {
  console.log(`Smoke test: ${baseUrl}\n`);

  let response = await call("GET", "/health");
  check("GET /health returns 200 and status ok", response.status === 200 && response.body.status === "ok", `status ${response.status} ${JSON.stringify(response.body)}`);

  const newUser = { name: "Smoke Test User", email, password };
  response = await call("POST", "/api/auth/register", newUser);
  const createdUser = response.body.user || {};
  const publicFieldsOk = ["id", "name", "email", "role", "created_at"].every((key) => key in createdUser);
  check("POST /api/auth/register returns 201 with a public user", response.status === 201 && publicFieldsOk, `status ${response.status} ${JSON.stringify(response.body)}`);
  check("register response has no password data", !JSON.stringify(response.body).includes("password"), JSON.stringify(response.body));

  response = await call("POST", "/api/auth/register", newUser);
  check("register with the same email returns 409", response.status === 409, `status ${response.status} ${JSON.stringify(response.body)}`);

  response = await call("POST", "/api/auth/login", { email, password });
  const token = response.body.token || "";
  check("POST /api/auth/login returns 200 with a token", response.status === 200 && token.length > 0, `status ${response.status} ${JSON.stringify(response.body)}`);

  response = await call("GET", "/api/auth/me", null, token);
  check("GET /api/auth/me returns the user for a valid token", response.status === 200 && response.body.user?.email === email, `status ${response.status} ${JSON.stringify(response.body)}`);

  response = await call("GET", "/api/auth/me");
  check("GET /api/auth/me returns 401 without a token", response.status === 401, `status ${response.status} ${JSON.stringify(response.body)}`);

  response = await call("GET", "/api/admin/users", null, token);
  check("GET /api/admin/users returns 403 for a normal user", response.status === 403, `status ${response.status} ${JSON.stringify(response.body)}`);

  response = await call("POST", "/api/auth/login", { email: adminEmail, password: adminPassword });
  const adminToken = response.body.token || "";
  check("admin login returns 200 with a token", response.status === 200 && adminToken.length > 0, `status ${response.status} ${JSON.stringify(response.body)}`);

  response = await call("GET", "/api/admin/users", null, adminToken);
  const users = response.body.users;
  check("GET /api/admin/users returns 200 with a user list", response.status === 200 && Array.isArray(users) && users.length > 0, `status ${response.status} ${JSON.stringify(response.body)}`);
  check("admin user list has no password data", !JSON.stringify(response.body).includes("password"), JSON.stringify(response.body));

  console.log(`\n${passed}/${total} checks passed.`);
  process.exitCode = passed === total ? 0 : 1;
}

main().catch((error) => {
  console.error(`\nCould not reach ${baseUrl}: ${error.message}`);
  console.error("Start the server first (npm start or uvicorn ...), then run this script again.");
  process.exitCode = 1;
});
