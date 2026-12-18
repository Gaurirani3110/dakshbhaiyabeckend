// Express app wiring. This file is already complete for the task.
// It mounts /health and the /api routes, returns JSON for unknown paths,
// and turns thrown errors into JSON responses.

const express = require("express");
const apiRoutes = require("../routes");
const errorHandler = require("./errorHandler");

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
app.use(errorHandler);

module.exports = app;
