// Test area: register
// Covers POST /api/auth/register.

const { test } = require("node:test");
const assert = require("node:assert/strict");
const {
  registerUser,
  uniqueEmail,
  DEFAULT_PASSWORD,
  findUserRowByEmail,
} = require("./helpers");

test("registers a new user and returns only the public user fields", async () => {
  const { response, payload } = await registerUser({ name: "Asha Rao" });

  assert.equal(response.status, 201);
  const user = response.body.user;
  assert.ok(user, "response body must contain a user object");
  assert.equal(typeof user.id, "number");
  assert.equal(user.name, "Asha Rao");
  assert.equal(user.email, payload.email);
  assert.equal(user.role, "user");
  assert.equal(typeof user.created_at, "string");
  assert.ok(!Number.isNaN(Date.parse(user.created_at)), "created_at must be a valid date string");
  assert.deepEqual(Object.keys(user).sort(), ["created_at", "email", "id", "name", "role"]);
  assert.ok(!JSON.stringify(response.body).includes(payload.password), "password must never be returned");
});

test("trims the name and normalizes the email to lowercase", async () => {
  const rawEmail = uniqueEmail("Mixed.Case");
  const { response, payload } = await registerUser({
    name: "  Asha Rao  ",
    email: `  ${rawEmail.toUpperCase()}  `,
  });

  assert.equal(response.status, 201);
  assert.equal(response.body.user.name, "Asha Rao");
  assert.equal(response.body.user.email, rawEmail.toLowerCase());
  assert.equal(payload.password, DEFAULT_PASSWORD);
});

test("ignores a role sent by the client and always creates a normal user", async () => {
  const { response } = await registerUser({ role: "admin" });

  assert.equal(response.status, 201);
  assert.equal(response.body.user.role, "user");
});

test("rejects a duplicate email even with different letter case or spaces", async () => {
  const first = await registerUser();
  assert.equal(first.response.status, 201);

  const second = await registerUser({ email: `  ${first.payload.email.toUpperCase()}  ` });

  assert.equal(second.response.status, 409);
  assert.equal(typeof second.response.body.error, "string");
  assert.ok(second.response.body.error.length > 0);
});

test("rejects invalid input with 422 and an error message", async () => {
  const valid = {
    name: "Valid Name",
    email: uniqueEmail(),
    password: DEFAULT_PASSWORD,
  };

  const cases = [
    ["missing name", { ...valid, name: undefined }],
    ["name too short after trim", { ...valid, name: " A " }],
    ["name too long", { ...valid, name: "A".repeat(81) }],
    ["name is not a string", { ...valid, name: 12345 }],
    ["missing email", { ...valid, email: undefined }],
    ["email has no @", { ...valid, email: "plain-address" }],
    ["email has no dot in the domain", { ...valid, email: "user@example" }],
    ["email has a space", { ...valid, email: "user name@example.com" }],
    ["missing password", { ...valid, password: undefined }],
    ["password shorter than 8 characters", { ...valid, password: "Short1!" }],
    ["password longer than 72 characters", { ...valid, password: "Aa1" + "x".repeat(70) }],
    ["password is not a string", { ...valid, password: 12345678 }],
  ];

  for (const [label, body] of cases) {
    const { response } = await registerUser(body);
    assert.equal(response.status, 422, `${label}: expected 422, got ${response.status}`);
    assert.equal(typeof response.body.error, "string", `${label}: response needs an error string`);
    assert.ok(response.body.error.length > 0, `${label}: error message must not be empty`);
  }
});

test("stores a bcrypt hash in the database, never the plain password", async () => {
  const { response, payload } = await registerUser();
  assert.equal(response.status, 201);

  const row = await findUserRowByEmail(payload.email);
  assert.ok(row, "user row must exist in the database");
  assert.notEqual(row.password_hash, payload.password);
  assert.match(row.password_hash, /^\$2[aby]\$/, "password_hash must be a bcrypt hash");
  assert.equal(row.role, "user");
});
