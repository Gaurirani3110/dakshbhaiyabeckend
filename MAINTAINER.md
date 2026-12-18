# Maintainer notes

This is the staff handoff for publishing and maintaining the authentication exercise. Students should use `README.md`.

## Student task

Students implement the route wiring, controllers, and auth guards/dependencies in one stack:

- Express: `express/src/routes/authRoutes.js` and `express/src/routes/adminRoutes.js`
- FastAPI: `fastapi/app/routes/auth_routes.py` and `fastapi/app/routes/admin_routes.py`

Controller files: Express `express/src/controllers/{authController,adminController,authMiddleware}.js`; FastAPI `fastapi/app/controllers/{auth_controller,admin_controller,auth_dependencies}.py`.

Database, security, JSON error handling, and response view function bodies are supplied. Controller and auth guard bodies are student work. The health route is complete. Keep `.github/workflows/`, `tests/`, and each stack's `fixed/` directory as the assessment driver and supporting implementation.

## Stack and route matrix

| Stack | Database | Local port | CI test files |
| --- | --- | --- | --- |
| Express | MongoDB 7 | 3000 | `health.test.js`, `register.test.js`, `login.test.js`, `me.test.js`, `admin.test.js` |
| FastAPI | PostgreSQL 16 | 8000 | `test_health.py`, `test_register.py`, `test_login.py`, `test_me.py`, `test_admin.py` |

The workflows use five independent jobs per stack. Each job starts its own database service and runs one test file. Path filters run only the selected stack when its folder changes. No deploy job or deploy secret is required.

## Local default admin

Name: `Admin`; email: `admin@test.com`; password: `Admin@4321`. The `.env.example` files define these values. Test fixtures override them with separate test-only accounts.

## Publishing

The local `origin` is configured to `https://github.com/Ujjwalit-Co/Authenthication-Authorization_Test1.git`. Do not push from this workspace. Publish with the organization's authorized account when the blank target is ready. Students should point their checkout's `origin` to a repository they own before pushing.

Keep student setup instructions, API contract, Postman use, and CI troubleshooting in `README.md`. The Postman collection should remain compatible with both local ports and the sample admin credentials.
