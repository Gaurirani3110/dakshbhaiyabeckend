// Admin routes. Mounted at /api/admin.

const express = require("express");
const router = express.Router();

const admincontroller=require("../controllers/admincontroller");
const { authenticate,requireAdmin}=require("../controllers/authmiddleware");
router.get("/users",authenticate,requireAdmin,admincontroller.listUsers);
// TODO: Import and connect the controller after authenticate and requireAdmin, in that order.
// TODO: Complete the router get request
// router.get("/users", ... , adminController.listUsers);

module.exports = router;

