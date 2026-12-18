// Test area: admin (authorization)
// Covers GET /api/admin/users and the role check.

const { test } = require("node:test");
const assert = require("node:assert/strict");
const {
  app,
  request,
  registerUser,
  createUserAndLogin,
  loginAsAdmin,
  makeToken,
  TEST_ADMIN_EMAIL,
} = require("./helpers");

test("returns 401 when the admin route is called without a token", async () => {
  const response = await request(app).get("/api/admin/users");

  assert.equal(response.status, 401);
  assert.equal(typeof response.body.error, "string");
});

test("returns 401 when the admin route is called with an invalid token", async () => {
  const response = await request(app)
    .get("/api/admin/users")
    .set("Authorization", "Bearer not-a-jwt");

  assert.equal(response.status, 401);
  assert.equal(typeof response.body.error, "string");
});

test("returns 403 when a normal user calls the admin route", async () => {
  const { token } = await createUserAndLogin();

  const response = await request(app).get("/api/admin/users").set("Authorization", `Bearer ${token}`);

  assert.equal(response.status, 403);
  assert.equal(typeof response.body.error, "string");
  assert.equal(response.body.users, undefined, "a forbidden response must not include the user list");
});

test("returns 403 when a token claims role admin but the database user is not an admin", async () => {
  const { user, email } = await createUserAndLogin();
  const forged = makeToken({ subject: user.id, role: "admin", email });

  const response = await request(app).get("/api/admin/users").set("Authorization", `Bearer ${forged}`);

  assert.equal(response.status, 403);
});

test("returns every user sorted by id for an admin, without password fields", async () => {
  const first = await registerUser({ name: "First User" });
  const second = await registerUser({ name: "Second User" });
  assert.equal(first.response.status, 201);
  assert.equal(second.response.status, 201);

  const adminLogin = await loginAsAdmin();
  assert.equal(adminLogin.status, 200);
  assert.equal(adminLogin.body.user.role, "admin");
  assert.equal(adminLogin.body.user.email, TEST_ADMIN_EMAIL);
  assert.equal(typeof adminLogin.body.token, "string");

  const response = await request(app)
    .get("/api/admin/users")
    .set("Authorization", `Bearer ${adminLogin.body.token}`);

  assert.equal(response.status, 200);
  assert.ok(Array.isArray(response.body.users), "response body must contain a users array");

  const users = response.body.users;
  const emails = users.map((user) => user.email);
  assert.ok(emails.includes(TEST_ADMIN_EMAIL), "admin must be in the list");
  assert.ok(emails.includes(first.payload.email), "first registered user must be in the list");
  assert.ok(emails.includes(second.payload.email), "second registered user must be in the list");

  const ids = users.map((user) => user.id);
  const sortedIds = [...ids].sort((a, b) => a - b);
  assert.deepEqual(ids, sortedIds, "users must be sorted by id ascending");
  assert.equal(new Set(ids).size, ids.length, "each user must appear only once");

  for (const user of users) {
    assert.deepEqual(Object.keys(user).sort(), ["created_at", "email", "id", "name", "role"]);
  }
  assert.ok(!JSON.stringify(response.body).includes("password"), "response must not contain password fields");
});
