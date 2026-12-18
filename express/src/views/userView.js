// View layer: return safe user data only (never password_hash).

function presentUser(user) {
  // TODO: return { id, name, email, role, created_at }
  return {};
}

function presentUserList(users) {
  // TODO: return { users: users.map(presentUser) }
  return { users: [] };
}

module.exports = { presentUser, presentUserList };

