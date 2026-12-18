// Fixed JSON error handler. Students connect routes, controllers, and guards.
function errorHandler(err, req, res, next) {
  if (err && (err.type === "entity.parse.failed" || err instanceof SyntaxError)) {
    return res.status(400).json({ error: "Invalid JSON body" });
  }
  if (res.headersSent) return next(err);
  console.error(err);
  return res.status(500).json({ error: "Internal server error" });
}

module.exports = errorHandler;
