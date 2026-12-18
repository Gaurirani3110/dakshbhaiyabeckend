// Admin routes. Mounted at /api/admin.

const express = require("express");
const router = express.Router();

// TODO: connect the controller after authenticate and requireAdmin, in that order.
// const adminController = require("../controllers/adminController");
// const { authenticate, requireAdmin } = require("../controllers/authMiddleware");
//
// router.get("/users", authenticate, requireAdmin, adminController.listUsers);

module.exports = router;

