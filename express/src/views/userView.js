// View layer: return safe user data only (never password_hash).

function presentUser(user) {
  return {
    id: user.id,
    name: user.name,
    email: user.email,
    role: user.role,
    created_at: user.created_at,
  };
}

function presentUserList(users) {
  return { users: users.map(presentUser) };
}

module.exports = { presentUser, presentUserList };

