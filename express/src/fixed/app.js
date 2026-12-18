// Express app wiring. This file is already complete for the task.
// It mounts /health and the /api routes, returns JSON for unknown paths,
// and turns thrown errors into JSON responses.

const express = require("express");
const apiRoutes = require("../routes");

const app = express();

app.disable("x-powered-by");
app.use(express.json());

app.get("/health", (req, res) => {
  res.status(200).json({ status: "ok" });
});

app.use("/api", apiRoutes);

// Unknown route.
app.use((req, res) => {
  res.status(404).json({ error: "Not found" });
});

// Error handler. Express 5 also sends rejected async handlers here.
app.use((err, req, res, next) => {
  if (err && (err.type === "entity.parse.failed" || err instanceof SyntaxError)) {
    return res.status(400).json({ error: "Invalid JSON body" });
  }
  console.error(err);
  if (res.headersSent) return next(err);
  return res.status(500).json({ error: "Internal server error" });
});

module.exports = app;
