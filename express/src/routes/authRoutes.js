// ROUTES LAYER (auth)
// The router is already mounted at /api/auth in src/routes/index.js.
//
// TODO (candidate): Connect the routes below.
// Uncomment the Example block, or write the same routes in your own style.
// Keep the paths and HTTP methods exactly as shown, because the tests call them.

const express = require("express");
const router = express.Router();

// Example (uncomment these lines):
// const authController = require("../controllers/authController");
// const { authenticate } = require("../middleware/authMiddleware");
//
// router.post("/register", authController.register);
// router.post("/login", authController.login);
// router.get("/me", authenticate, authController.me);

module.exports = router;
