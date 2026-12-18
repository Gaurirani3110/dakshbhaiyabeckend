// Test area: me (authentication)
// Covers GET /api/auth/me and the Bearer token check.

const { test } = require("node:test");
const assert = require("node:assert/strict");
const {
  app,
  request,
  createUserAndLogin,
  makeToken,
} = require("./helpers");

test("returns 200 with the current user for a valid token", async () => {
  const { user, token } = await createUserAndLogin({ name: "Me User" });

  const response = await request(app).get("/api/auth/me").set("Authorization", `Bearer ${token}`);

  assert.equal(response.status, 200);
  assert.deepEqual(response.body, {
    user: {
      id: user.id,
      name: user.name,
      email: user.email,
      role: "user",
      created_at: user.created_at,
    },
  });
  assert.ok(!JSON.stringify(response.body).includes("password"), "response must not contain a password field");
});

test("returns 401 when the Authorization header is missing", async () => {
  const response = await request(app).get("/api/auth/me");

  assert.equal(response.status, 401);
  assert.equal(typeof response.body.error, "string");
});

test("returns 401 for a malformed Authorization header", async () => {
  const headers = ["Token abc.def.ghi", "Basic dXNlcjpwYXNz", "Bearer"];

  for (const value of headers) {
    const response = await request(app).get("/api/auth/me").set("Authorization", value);
    assert.equal(response.status, 401, `expected 401 for header '${value}', got ${response.status}`);
    assert.equal(typeof response.body.error, "string");
  }
});

test("returns 401 for a token that is not a valid JWT", async () => {
  const response = await request(app).get("/api/auth/me").set("Authorization", "Bearer not-a-jwt");

  assert.equal(response.status, 401);
  assert.equal(typeof response.body.error, "string");
});

test("returns 401 for a valid-looking token signed with the wrong secret", async () => {
  const { user, email } = await createUserAndLogin();
  const forged = makeToken({ subject: user.id, email, secret: "wrong-secret-for-this-test-at-least-32-chars" });

  const response = await request(app).get("/api/auth/me").set("Authorization", `Bearer ${forged}`);

  assert.equal(response.status, 401);
});

test("returns 401 for an expired token", async () => {
  const { user, email } = await createUserAndLogin();
  const expired = makeToken({ subject: user.id, email, expiresInSeconds: -60 });

  const response = await request(app).get("/api/auth/me").set("Authorization", `Bearer ${expired}`);

  assert.equal(response.status, 401);
});

test("returns 401 for a valid token whose user does not exist", async () => {
  const ghost = makeToken({ subject: 999999, role: "user", email: "ghost@example.com" });

  const response = await request(app).get("/api/auth/me").set("Authorization", `Bearer ${ghost}`);

  assert.equal(response.status, 401);
});

test("returns 401 for a tampered token", async () => {
  const { token } = await createUserAndLogin();

  const response = await request(app)
    .get("/api/auth/me")
    .set("Authorization", `Bearer ${token}x`);

  assert.equal(response.status, 401);
});
