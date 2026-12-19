// Auth routes. Mounted at /api/auth.

const express = require("express");
const router = express.Router();

router.post("/register", authController.register);
router.post("/login", authController.login);
router.get("/me", authenticate, authController.me);
// TODO: connect each endpoint to its controller; protect /me with authenticate.
// const authController = require("../controllers/authController");
// const { authenticate } = require("../controllers/authMiddleware");

module.exports = router;