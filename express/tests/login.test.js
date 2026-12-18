// Test area: login
// Covers POST /api/auth/login.

const { test } = require("node:test");
const assert = require("node:assert/strict");
const {
  app,
  request,
  registerUser,
  loginUser,
  uniqueEmail,
  makeToken,
  jwt,
  TEST_JWT_SECRET,
  DEFAULT_PASSWORD,
} = require("./helpers");

test("returns a token and the public user for valid credentials", async () => {
  const { response: registerResponse, payload } = await registerUser({ name: "Login User" });
  assert.equal(registerResponse.status, 201);

  const response = await loginUser(payload.email, payload.password);

  assert.equal(response.status, 200);
  assert.equal(typeof response.body.token, "string");
  assert.equal(response.body.token.split(".").length, 3, "token must be a JWT with three parts");
  assert.deepEqual(response.body.user, registerResponse.body.user);
  assert.ok(!JSON.stringify(response.body).includes(payload.password), "password must never be returned");
});

test("accepts email with different letter case and extra spaces", async () => {
  const { response: registerResponse, payload } = await registerUser();
  assert.equal(registerResponse.status, 201);

  const response = await loginUser(`  ${payload.email.toUpperCase()}  `, payload.password);

  assert.equal(response.status, 200);
  assert.equal(typeof response.body.token, "string");
});

test("rejects a wrong password and an unknown email with the same 401 error", async () => {
  const { response: registerResponse, payload } = await registerUser();
  assert.equal(registerResponse.status, 201);

  const wrongPassword = await loginUser(payload.email, "WrongPassword1");
  const unknownEmail = await loginUser(uniqueEmail("nobody"), DEFAULT_PASSWORD);

  for (const response of [wrongPassword, unknownEmail]) {
    assert.equal(response.status, 401);
    assert.equal(typeof response.body.error, "string");
    assert.ok(response.body.error.length > 0);
  }
  assert.equal(
    wrongPassword.body.error,
    unknownEmail.body.error,
    "both failures must use the same message so the API does not reveal which emails exist"
  );
});

test("rejects missing login fields with 422", async () => {
  const { payload } = await registerUser();

  const cases = [
    {},
    { email: payload.email },
    { password: payload.password },
    { email: 123, password: payload.password },
  ];

  for (const body of cases) {
    const response = await request(app).post("/api/auth/login").send(body);
    assert.equal(response.status, 422, `expected 422 for ${JSON.stringify(body)}, got ${response.status}`);
    assert.equal(typeof response.body.error, "string");
  }
});

test("the token is an HS256 JWT with the user id, role, email, and an expiry", async () => {
  const { response: registerResponse, payload } = await registerUser();
  assert.equal(registerResponse.status, 201);
  const user = registerResponse.body.user;

  const response = await loginUser(payload.email, payload.password);
  assert.equal(response.status, 200);

  const decoded = jwt.verify(response.body.token, TEST_JWT_SECRET, { algorithms: ["HS256"] });

  assert.equal(decoded.sub, String(user.id));
  assert.equal(decoded.role, "user");
  assert.equal(decoded.email, payload.email);
  assert.equal(typeof decoded.iat, "number");
  assert.equal(typeof decoded.exp, "number");
  const lifetime = decoded.exp - decoded.iat;
  assert.ok(lifetime >= 3500 && lifetime <= 3700, `expected about 3600 seconds lifetime, got ${lifetime}`);

  // A token signed with a different secret must not verify with the app secret.
  const forged = makeToken({ subject: user.id, email: payload.email, secret: "a-different-secret-that-is-long-enough-123" });
  assert.throws(() => jwt.verify(forged, TEST_JWT_SECRET, { algorithms: ["HS256"] }));
});
