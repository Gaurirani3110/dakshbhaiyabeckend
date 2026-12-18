// JWT helpers. These are already complete. Use them in login and in auth middleware.
//
// A token contains:
//   sub   -> user id as a string (JWT standard)
//   role  -> user role at the time of login
//   email -> user email at the time of login
//   iat   -> issued-at time (added by jsonwebtoken)
//   exp   -> expiry time (added by jsonwebtoken)

const jwt = require("jsonwebtoken");
const config = require("../config/config");

function signToken(user) {
  return jwt.sign(
    {
      sub: String(user.id),
      role: user.role,
      email: user.email,
    },
    config.jwtSecret,
    {
      algorithm: "HS256",
      expiresIn: config.jwtExpiresInSeconds,
    }
  );
}

// Returns the payload if the token is valid.
// Throws an error if the token is expired, has a bad signature, or is malformed.
function verifyToken(token) {
  return jwt.verify(token, config.jwtSecret, { algorithms: ["HS256"] });
}

module.exports = { signToken, verifyToken };
