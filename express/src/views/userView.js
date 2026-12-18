// VIEW LAYER (output shape)
// Controllers should return data through these functions.
// Never include password_hash in a response.

function presentUser(user) {
  // TODO (candidate):
  // Return a safe public view of one user row as an object:
  //   { id: ..., name: ..., email: ..., role: ..., created_at: ... }
  // Controllers wrap it as { user: presentUser(user) }.
  // Do not add password_hash or any extra fields.
  return {};
}

function presentUserList(users) {
  // TODO (candidate):
  // Return { users: [presentUser(user), ...] }
  return { users: [] };
}

module.exports = { presentUser, presentUserList };
