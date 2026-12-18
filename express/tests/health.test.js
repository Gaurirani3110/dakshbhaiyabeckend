// Test area: health
// This test passes from the start. It checks that the app starts and answers.

const { test } = require("node:test");
const assert = require("node:assert/strict");
const { app, request } = require("./helpers");

test("GET /health returns 200 and { status: 'ok' }", async () => {
  const response = await request(app).get("/health");

  assert.equal(response.status, 200);
  assert.deepEqual(response.body, { status: "ok" });
});
