# Backend Authentication Starter (Express or FastAPI)

This repository is a small practical task for the Ujjwalit Developers Program.

You will build a basic authentication and authorization API in **one** of two folders:

- `express/` — Node.js + Express + MongoDB
- `fastapi/` — Python + FastAPI + MongoDB

Both folders have the **same API**, the **same behavior**, and the **same tests**. Pick the folder you know best. You do not need to touch the other folder.

The project already gives you:

- working app setup, database connection, user model, password hashing, and JWT helpers;
- empty stubs for routes, controllers, views, and auth checks;
- tests (driver code) that call your API and tell you what is missing;
- GitHub Actions workflows that run every test area as a separate job and deploy after all tests pass.

Your job is to connect the routes and write the controller, view, and auth-check logic so all tests pass.

---

## Contents

1. [What you will build](#1-what-you-will-build)
2. [What is in this repository](#2-what-is-in-this-repository)
3. [Before you start](#3-before-you-start)
4. [Step 1: Make your own copy (fork)](#4-step-1-make-your-own-copy-fork)
5. [Step 2: Pick one folder](#5-step-2-pick-one-folder)
6. [Step 3: Run locally](#6-step-3-run-locally)
7. [API contract](#7-api-contract)
8. [Which files to edit](#8-which-files-to-edit)
9. [Run the tests locally](#9-run-the-tests-locally)
10. [Commit and push only your folder](#10-commit-and-push-only-your-folder)
11. [CI: tests on every push](#11-ci-tests-on-every-push)
12. [Deploy (CD) on Render](#12-deploy-cd-on-render)
13. [Final step: send the links in the WhatsApp group](#13-final-step-send-the-links-in-the-whatsapp-group)
14. [Common errors and fixes](#14-common-errors-and-fixes)
15. [Database choices (MongoDB and PostgreSQL)](#15-database-choices-mongodb-and-postgresql)
16. [Rules and submission checklist](#16-rules-and-submission-checklist)

---

## 1. What you will build

A small JSON API with four protected/public features:

| Feature | What it does |
| --- | --- |
| Register | Create a user with name, email, and password. Hash the password. Always create role `user`. |
| Login | Check email and password. Return a JWT token and the public user. |
| Me | Return the logged-in user from the `Authorization: Bearer <token>` header. |
| Admin users | Return all users, but only for an admin. A normal user gets `403`. |

This task practices:

- authentication (who are you?) and authorization (what are you allowed to do?);
- MVC layers: routes → controllers → models, and views for the output shape;
- validation, password hashing, JWT checks, and role checks;
- using tests and CI to know what is failing.

---

## 2. What is in this repository

```
.
├── README.md                          <- this file (read it first)
├── MAINTAINER.md                      <- notes for the Ujjwalit team
├── .gitignore                         <- keeps .env, dependencies, and caches out of Git
├── .github/workflows/
│   ├── ci-cd-express.yml              <- Express test jobs + deploy
│   └── ci-cd-fastapi.yml              <- FastAPI test jobs + deploy
├── scripts/
│   ├── smoke-test.js                  <- Node smoke test for a running server
│   └── smoke_test.py                  <- Python smoke test for a running server
├── postman/
│   └── Ujjwalit-Auth-API.postman_collection.json  <- importable route collection
├── express/                           <- choose this folder OR fastapi/
│   ├── .env.example                   <- copy to .env; never commit .env
│   ├── .node-version                  <- Node version used by Render
│   ├── package.json                   <- dependencies and npm scripts
│   ├── package-lock.json              <- exact dependency versions
│   ├── server.js                      <- starts the HTTP server
│   ├── src/
│   │   ├── app.js                     <- Express wiring and /health
│   │   ├── config.js                  <- reads .env / environment variables
│   │   ├── db/database.js             <- MongoDB connection and admin seed
│   │   ├── models/userModel.js        <- user database queries
│   │   ├── routes/index.js            <- mounts the two routers at /api
│   │   ├── routes/authRoutes.js       <- TODO: register, login, me
│   │   ├── routes/adminRoutes.js      <- TODO: admin users
│   │   ├── controllers/authController.js   <- TODO: auth logic
│   │   ├── controllers/adminController.js  <- TODO: admin logic
│   │   ├── middleware/authMiddleware.js    <- TODO: Bearer token + role checks
│   │   ├── views/userView.js          <- TODO: safe output shape
│   │   └── utils/password.js, token.js     <- bcrypt + JWT helpers (done)
│   └── tests/
│       ├── helpers.js                 <- test setup and MongoDB helpers (read only)
│       ├── health.test.js             <- 1 test
│       ├── register.test.js           <- 6 tests
│       ├── login.test.js              <- 5 tests
│       ├── me.test.js                 <- 8 tests
│       └── admin.test.js              <- 5 tests
└── fastapi/                           <- choose this folder OR express/
    ├── .env.example                   <- copy to .env; never commit .env
    ├── .python-version                <- Python version used by Render
    ├── requirements.txt               <- runtime packages
    ├── requirements-dev.txt           <- pytest / HTTP test packages
    ├── app/
    │   ├── main.py                    <- FastAPI wiring and /health
    │   ├── config.py                  <- reads .env / environment variables
    │   ├── database.py                <- MongoDB connection and admin seed
    │   ├── models/user.py             <- request body shapes
    │   ├── models/user_model.py       <- user database queries
    │   ├── routes/auth_routes.py      <- TODO: register, login, me
    │   ├── routes/admin_routes.py     <- TODO: admin users
    │   ├── controllers/auth_controller.py   <- TODO: auth logic
    │   ├── controllers/admin_controller.py  <- TODO: admin logic
    │   ├── middleware/auth_dependencies.py  <- TODO: Bearer token + role checks
    │   ├── views/user_view.py         <- TODO: safe output shape
    │   ├── utils/security.py          <- bcrypt + JWT helpers (done)
    │   └── __init__.py files          <- package markers (leave alone)
    └── tests/
        ├── conftest.py                <- test setup and MongoDB helpers (read only)
        ├── support.py                 <- shared test data / token helper (read only)
        ├── test_health.py             <- 1 test
        ├── test_register.py           <- 6 tests
        ├── test_login.py              <- 5 tests
        ├── test_me.py                 <- 8 tests
        └── test_admin.py              <- 5 tests
```

Files with `TODO` are the files you must change. Other files are already complete. The stubs have short comments and the main helper calls already imported.

### File-by-file guide

Use this as a map. **Change** means the file is part of your task. **Read only** means it is already complete — read it to learn the contract, but do not edit it to make a test pass. **If needed** means you only touch it for local config, PostgreSQL practice, or deployment.

#### Shared root files

| File | What it does | What you do |
| --- | --- | --- |
| `README.md` | These instructions, the API contract, and the checklist. | Read only. Keep it open while you work. |
| `MAINTAINER.md` | Notes for the Ujjwalit team about workflows and deployment. | Read only. |
| `.gitignore` | Prevents `.env`, `node_modules/`, `.venv/`, and caches from being committed. | Read only. Do not remove entries. |
| `.github/workflows/ci-cd-express.yml` | Runs five Express test jobs on every push; deploys from `main` when they pass. | Read only for the task. See section 15 if you choose PostgreSQL in CI. |
| `.github/workflows/ci-cd-fastapi.yml` | Same, for FastAPI. | Read only for the task. See section 15 if you choose PostgreSQL in CI. |
| `scripts/smoke-test.js` | Sends 11 real HTTP requests to a running server (Node, no extra install). | Run only. Read it to see the checks. |
| `scripts/smoke_test.py` | Same smoke test in Python's standard library. | Run only. Read it to see the checks. |
| `postman/Ujjwalit-Auth-API.postman_collection.json` | Nine requests in order, with tokens saved into Postman variables. | Import it and set `baseUrl`. Do not edit the file. |

#### Express files (`express/`)

| File | What it does | What you do |
| --- | --- | --- |
| `.env.example` | Template for port, MongoDB URL, JWT secret, and seeded admin. | **If needed:** copy to `.env` and change local values. Never commit `.env`. |
| `.node-version` | Tells Render which Node version to use. | Read only. |
| `package.json` | Lists `express`, `mongodb`, `bcryptjs`, `jsonwebtoken`, and the `start` / `dev` / `test` scripts. | Read only for the task. Add `pg` here only for PostgreSQL practice. |
| `package-lock.json` | Locks exact package versions. | Generated by `npm install`; never hand-edit. Commit it if you add a dependency. |
| `server.js` | Waits for MongoDB, then starts the server and prints the local URLs. | Read only. This is the file `npm start` runs. |
| `src/app.js` | Creates the Express app, serves `/health`, mounts `/api`, handles JSON errors. | Read only. |
| `src/config.js` | Reads `.env` and supplies defaults such as port `3000` and MongoDB URI. | Read only. Change `.env`, not this file. |
| `src/db/database.js` | Connects to MongoDB, creates the unique-email index, and seeds the admin user. | Read only for MongoDB. See section 15 if you switch to PostgreSQL. |
| `src/models/userModel.js` | Complete MongoDB queries: find by id/email, create, list all. | Read only for MongoDB. Contains commented PostgreSQL notes. |
| `src/routes/index.js` | Mounts auth routes at `/api/auth` and admin routes at `/api/admin`. | Read only. |
| `src/routes/authRoutes.js` | Empty router for `POST /register`, `POST /login`, `GET /me`. | **Change:** uncomment the example block. |
| `src/routes/adminRoutes.js` | Empty router for `GET /users`. | **Change:** uncomment the example block. |
| `src/controllers/authController.js` | Stubs for `register`, `login`, `me` with numbered steps. | **Change:** implement the logic. |
| `src/controllers/adminController.js` | Stub for `listUsers`. | **Change:** call the model and view. |
| `src/middleware/authMiddleware.js` | Stubs for `authenticate` and `requireAdmin`. | **Change:** verify Bearer tokens and check the database role. |
| `src/views/userView.js` | Stubs for `presentUser` and `presentUserList`. | **Change:** return only public fields. |
| `src/utils/password.js` | Ready bcrypt helpers (`hashPassword`, `verifyPassword`). | Read only. Call them from controllers. |
| `src/utils/token.js` | Ready JWT helpers (`signToken`, `verifyToken`). | Read only. Call them from controllers/middleware. |
| `tests/helpers.js` | Starts the app with a unique MongoDB test database and exports request helpers. | Read only. Never edit to make a test pass. |
| `tests/health.test.js` | Checks `GET /health`. Already passes. | Read only. |
| `tests/register.test.js` | Six register tests, including hashing and validation. | Read only. Use it as the register spec. |
| `tests/login.test.js` | Five login tests, including JWT claims. | Read only. Use it as the login spec. |
| `tests/me.test.js` | Eight token/authentication tests. | Read only. Use it as the `me` spec. |
| `tests/admin.test.js` | Five role/authorization tests. | Read only. Use it as the admin spec. |

#### FastAPI files (`fastapi/`)

| File | What it does | What you do |
| --- | --- | --- |
| `.env.example` | Template for port, MongoDB URL, JWT secret, and seeded admin. | **If needed:** copy to `.env` and change local values. Never commit `.env`. |
| `.python-version` | Tells Render which Python version to use. | Read only. |
| `requirements.txt` | Runtime packages: FastAPI, uvicorn, PyJWT, bcrypt, dotenv, pymongo. | Read only for the task. Add `psycopg[binary]` only for PostgreSQL practice. |
| `requirements-dev.txt` | Adds pytest and the HTTP client packages used by tests. | Read only for the task. |
| `app/main.py` | Creates the FastAPI app, serves `/health`, mounts routers, formats errors. | Read only. |
| `app/config.py` | Reads `.env` and supplies defaults such as port `8000` and MongoDB URI. | Read only. Change `.env`, not this file. |
| `app/database.py` | Connects to MongoDB, creates the unique-email index, seeds admin, provides `get_db`. | Read only for MongoDB. See section 15 if you switch to PostgreSQL. |
| `app/models/user.py` | Pydantic request shapes for register and login. | Read only. FastAPI validates these before your controller runs. |
| `app/models/user_model.py` | Complete MongoDB queries: find by id/email, create, list all. | Read only for MongoDB. Contains commented PostgreSQL notes. |
| `app/routes/auth_routes.py` | Empty router for `POST /register`, `POST /login`, `GET /me`. | **Change:** uncomment the example block. |
| `app/routes/admin_routes.py` | Empty router for `GET /users`. | **Change:** uncomment the example block. |
| `app/controllers/auth_controller.py` | Stubs for `register`, `login`, `me` with numbered steps. | **Change:** implement the logic. |
| `app/controllers/admin_controller.py` | Stub for `list_users`. | **Change:** call the model and view. |
| `app/middleware/auth_dependencies.py` | Stubs for `get_current_user` and `require_admin` (FastAPI calls these dependencies). | **Change:** verify Bearer tokens and check the database role. |
| `app/views/user_view.py` | Stubs for `present_user` and `present_user_list`. | **Change:** return only public fields. |
| `app/utils/security.py` | Ready bcrypt and JWT helpers. | Read only. Call them from controllers/dependencies. |
| `app/__init__.py`, `app/*/__init__.py` | Package markers so Python can import `app.routes`, `app.models`, etc. | Read only; leave them alone. |
| `tests/conftest.py` | Creates a unique MongoDB test database and drops it after the run. | Read only. Never edit to make a test pass. |
| `tests/support.py` | Shared password, admin values, and token-making helper. | Read only. |
| `tests/test_health.py` | Checks `GET /health`. Already passes. | Read only. |
| `tests/test_register.py` | Six register tests, including hashing and validation. | Read only. Use it as the register spec. |
| `tests/test_login.py` | Five login tests, including JWT claims. | Read only. Use it as the login spec. |
| `tests/test_me.py` | Eight token/authentication tests. | Read only. Use it as the `me` spec. |
| `tests/test_admin.py` | Five role/authorization tests. | Read only. Use it as the admin spec. |

Your local copies (`express/.env`, `express/node_modules/`, `fastapi/.env`, `fastapi/.venv/`, `__pycache__/`) are created when you set up and are ignored by Git. Do not commit them.

For the order in which to open these files, see [Start here (do these in order)](#start-here-do-these-in-order).

---

## 3. Before you start

Install these tools:

- Git
- A GitHub account
- MongoDB running locally on `localhost:27017` (MongoDB Community Server), or a MongoDB Atlas connection string
- **Express path:** Node.js 20.12 or newer (Node 22 is recommended)
- **FastAPI path:** Python 3.11 or newer (Python 3.12 is recommended)

The app stores users in MongoDB. Tests create their own temporary MongoDB database, so you do not need to create any database by hand. Keep MongoDB running while you start the app or run tests.

Check your versions in a terminal (Git Bash, PowerShell, or Windows Terminal):

```bash
git --version
mongod --version
node --version
npm --version
python --version
```

If `python` does not open Python 3 on Windows, try:

```powershell
py --version
```

If `py --version` works, use `py` instead of `python` in the FastAPI commands below.

> **Note for Windows PowerShell:** some examples use `cp`. In PowerShell you can use `Copy-Item` instead. For example: `Copy-Item .env.example .env`. The rest of the Git and npm commands are the same.

---

## 4. Step 1: Make your own copy (fork)

You cannot push to the Ujjwalit repository. You do not have write access there. That is intentional.

Make your own copy:

1. Open the repository link you received.
2. Click **Fork** (top right), then click **Create fork**.
3. Open **your fork** on GitHub. Its URL looks like `https://github.com/<your-username>/<repo-name>`.
4. Click **Code**, copy the HTTPS URL, and clone your fork:

```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
```

Replace `<your-username>` and `<repo-name>` with your real values.

From now on, `origin` is your fork. Push only to `origin`.

If you already cloned the Ujjwalit repository by mistake, or your `origin` points to the wrong URL, see [Change the remote URL](#change-the-remote-url-to-your-fork-and-push) in the Common errors section.

---

## 5. Step 2: Pick one folder

Pick **one**:

- `express/` — if you want to write JavaScript (Node.js + Express)
- `fastapi/` — if you want to write Python (FastAPI)

Work only inside that folder. Do not edit, commit, or push the other folder.

Why? CI runs only for the folder that changed. If you push changes to both folders, both test workflows run, and the untouched folder will fail because its stubs are still empty.

---

## 6. Step 3: Run locally

### Start here (do these in order)

This is the shortest path through the files:

1. **Start MongoDB** on `localhost:27017` and leave it running. Both stacks and their tests need it.
2. **Pick one folder** (`express/` or `fastapi/`) and copy its `.env.example` to `.env`. The MongoDB lines are already active; you do not need to change them for local work.
3. **Install and start** that stack with the commands in Option A or B below.
4. **Open the health URL** from the table below. If it does not return `{"status":"ok"}`, stop and fix the setup before writing code.
5. **Run the health test only** (`npm test -- tests/health.test.js` or `python -m pytest tests/test_health.py -q`). It should pass. This proves the test setup works.
6. **Read the failing test for one area**, starting with `register`. The test file is the exact specification.
7. **Connect the routes first** (`authRoutes.js` / `auth_routes.js`, then `adminRoutes.js` / `admin_routes.py`). The failures change from `404` to `501`, which means the request is reaching your code.
8. **Write the views next** (`userView.js` / `user_view.py`). Every controller must use them so no `password_hash` leaks.
9. **Write the controllers** in this order: register → login → me → admin. Run the matching test file after each one.
10. **Write the auth checks** (`authMiddleware.js` / `auth_dependencies.py`) before the `me` and admin areas; those tests call protected routes.
11. **Run the full test suite**, then the smoke test against the running server.
12. **Commit and push only your chosen folder**, then check the five CI jobs.

You do not need to touch `config.js` / `config.py`, `database.js` / `database.py`, or the user model. They are already complete for MongoDB.

### Local URLs (use these exactly)

These are the URLs for the defaults in `.env.example`. If you change `PORT` in your `.env`, change the port in these URLs too. The base URL is an API server, not a homepage — append the paths shown in section 7.

| What | Express | FastAPI |
| --- | --- | --- |
| Server base URL | `http://localhost:3000` | `http://localhost:8000` |
| Health check | `http://localhost:3000/health` | `http://localhost:8000/health` |
| Register | `http://localhost:3000/api/auth/register` | `http://localhost:8000/api/auth/register` |
| Login | `http://localhost:3000/api/auth/login` | `http://localhost:8000/api/auth/login` |
| Me | `http://localhost:3000/api/auth/me` | `http://localhost:8000/api/auth/me` |
| Admin users | `http://localhost:3000/api/admin/users` | `http://localhost:8000/api/admin/users` |
| Interactive API docs | Not included | `http://localhost:8000/docs` |
| OpenAPI JSON | Not included | `http://localhost:8000/openapi.json` |
| MongoDB connection | `mongodb://localhost:27017` | `mongodb://localhost:27017` |
| Database name | `ujjwalit_auth` | `ujjwalit_auth` |

Both stacks connect to MongoDB at `mongodb://localhost:27017` by default. If your MongoDB runs elsewhere, copy `.env.example` to `.env` first and change `MONGODB_URI` (and `MONGODB_DB` if you want a different database name).

### Option A: Express

Commands for Git Bash, macOS, or Linux:

```bash
cd express
npm install
cp .env.example .env
npm start
```

Windows PowerShell equivalent for the copy step:

```powershell
Copy-Item .env.example .env
```

`npm start` starts the server at base URL **`http://localhost:3000`**. Leave it running and open a second terminal for other commands. Your first check is **`http://localhost:3000/health`**; the API routes are under `http://localhost:3000/api/`.

Optional auto-restart while editing:

```bash
npm run dev
```

Check that the app is alive:

```bash
curl http://localhost:3000/health
```

Expected output:

```json
{"status":"ok"}
```

Want to try every route (register, login, me, admin) while the server is running? See [Try every route against a running server](#try-every-route-against-a-running-server-smoke-test) below.

Run all tests:

```bash
npm test
```

Run one test area:

```bash
npm test -- tests/register.test.js
```

### Option B: FastAPI

Go to the `fastapi/` folder and create a virtual environment:

```bash
cd fastapi
python -m venv .venv
```

Activate it. Use the command that matches your terminal:

**Git Bash:**

```bash
source .venv/Scripts/activate
```

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell says running scripts is disabled, see [PowerShell: running scripts is disabled](#powershell-running-scripts-is-disabled) in the Common errors section. You can also skip activation and run `.venv\Scripts\python.exe` directly (commands are in that section).

**Windows Command Prompt (cmd):**

```bat
.venv\Scripts\activate.bat
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

After activation, your prompt usually starts with `(.venv)`. Install dependencies and set up `.env`:

```bash
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
cp .env.example .env
```

Windows PowerShell equivalent for the copy step:

```powershell
Copy-Item .env.example .env
```

Start the server:

```bash
uvicorn app.main:app --reload --port 8000
```

`uvicorn` starts the server at base URL **`http://localhost:8000`**. Leave it running and open a second terminal for other commands. Your first check is **`http://localhost:8000/health`**; interactive docs are at **`http://localhost:8000/docs`**, and the API routes are under `http://localhost:8000/api/`.

Check that the app is alive:

```bash
curl http://localhost:8000/health
```

Expected output:

```json
{"status":"ok"}
```

Want to try every route (register, login, me, admin) while the server is running? See [Try every route against a running server](#try-every-route-against-a-running-server-smoke-test) below.

Run all tests:

```bash
python -m pytest -q
```

Run one test area:

```bash
python -m pytest tests/test_register.py -q
```

> Interactive API docs (FastAPI only): open `http://localhost:8000/docs` while the server is running. You can try the endpoints there too.

---

## 7. API contract

Both folders must behave exactly like this contract. The tests check it.

### Common rules

- Request and response bodies are JSON.
- Every error response has an `error` string:

```json
{"error": "Some useful message"}
```

- Status codes used in this task:

| Status | Meaning in this task |
| --- | --- |
| `200` | Success for login, me, and admin users |
| `201` | User created by register |
| `401` | Missing, malformed, invalid, expired, or unknown-user token |
| `403` | Valid user, but not an admin |
| `409` | Email is already registered |
| `422` | Invalid input (missing field, wrong type, failed rule) |

- Never return `password_hash` or the plain password in any response.
- A user object in a response has exactly these five fields:

```json
{
  "id": 1,
  "name": "Asha Rao",
  "email": "asha@example.com",
  "role": "user",
  "created_at": "2026-01-01T10:00:00.000Z"
}
```

`created_at` can be any valid ISO date-time string. It is created by the model. Do not create it in the controller.

### An admin user already exists

On first start, the app creates one admin user from these `.env` values:

| Variable | Value in `.env.example` |
| --- | --- |
| `ADMIN_NAME` | `Admin User` |
| `ADMIN_EMAIL` | `admin@example.com` |
| `ADMIN_PASSWORD` | `Admin@12345` |

You can log in as this admin to test the admin route. Tests use their own test values, so you do not need to change `.env` for tests.

### 7.1 Health check

`GET /health`

No token needed. This endpoint is already complete.

Response `200`:

```json
{"status": "ok"}
```

### 7.2 Register

`POST /api/auth/register`

No token needed.

Request body:

```json
{
  "name": "Asha Rao",
  "email": "asha@example.com",
  "password": "Passw0rd!"
}
```

Rules:

1. `name`, `email`, and `password` must be strings. If not, return `422`.
2. Trim spaces from `name` and `email`. Lowercase `email`. Do **not** trim the password.
3. Validate these rules. If any fails, return `422` with `{ "error": "..." }`:
   - `name`: 2 to 80 characters after trim.
   - `email`: simple email format, at most 254 characters. A pattern that passes all tests: `^[^\s@]+@[^\s@]+\.[^\s@]+$`
   - `password`: 8 to 72 characters.
4. If a user with the normalized email already exists, return `409`.
5. Hash the password with the provided password helper. Create the user with role `"user"`.
6. **Ignore any `role` sent by the client.** If the body says `"role": "admin"`, the user must still get `"user"`.
7. Return `201` with `{ "user": <public user object> }`.

Success response `201`:

```json
{
  "user": {
    "id": 2,
    "name": "Asha Rao",
    "email": "asha@example.com",
    "role": "user",
    "created_at": "2026-01-01T10:00:00.000Z"
  }
}
```

Example request (Git Bash):

```bash
curl -i -X POST http://localhost:3000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"name":"Asha Rao","email":"asha@example.com","password":"Passw0rd!"}'
```

For FastAPI, change the port to `8000`. For other backends, change it to your URL.

### 7.3 Login

`POST /api/auth/login`

No token needed.

Request body:

```json
{
  "email": "asha@example.com",
  "password": "Passw0rd!"
}
```

Rules:

1. `email` and `password` must be non-empty strings. If not, return `422`.
2. Trim spaces from `email` and lowercase it. Do **not** trim the password.
3. Find the user by email and check the password with the provided password helper.
4. If the email is unknown **or** the password is wrong, return `401` with the **same** message in both cases. This stops the API from revealing which emails exist. Example message: `Invalid email or password`.
5. Return `200` with a token and the public user:

```json
{
  "token": "<jwt>",
  "user": {
    "id": 2,
    "name": "Asha Rao",
    "email": "asha@example.com",
    "role": "user",
    "created_at": "2026-01-01T10:00:00.000Z"
  }
}
```

The token helper in your folder creates a valid JWT for you. It uses:

- algorithm `HS256`;
- payload `sub` (user id as a string), `role`, `email`, `iat`, `exp`;
- expiry from `JWT_EXPIRES_IN_SECONDS` (default 3600 seconds).

Use the provided helper. Do not write your own token format.

Example request (Git Bash):

```bash
curl -i -X POST http://localhost:3000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"asha@example.com","password":"Passw0rd!"}'
```

For FastAPI, change the port to `8000`. For other backends, change it to your URL.

### 7.4 Me

`GET /api/auth/me`

Needs header:

```
Authorization: Bearer <token>
```

Rules:

1. The header must be exactly two parts: `Bearer` and a non-empty token. Otherwise return `401`.
2. Verify the token with the provided token helper. If it is invalid, expired, or signed with a different secret, return `401`.
3. Read the user id from `sub` and load the user from the database. If the user does not exist, return `401`.
4. Return `200` with the public user:

```json
{
  "user": {
    "id": 2,
    "name": "Asha Rao",
    "email": "asha@example.com",
    "role": "user",
    "created_at": "2026-01-01T10:00:00.000Z"
  }
}
```

Example (Git Bash):

```bash
# Log in and save the token in a shell variable
TOKEN=$(curl -s -X POST http://localhost:3000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"asha@example.com","password":"Passw0rd!"}' \
  | python -c "import sys, json; print(json.load(sys.stdin)['token'])")

curl -i http://localhost:3000/api/auth/me -H "Authorization: Bearer $TOKEN"
```

For FastAPI, change the port to `8000`. In PowerShell, use `curl.exe`, and replace `$TOKEN` with the token text you copied from the login response.

### 7.5 Admin users

`GET /api/admin/users`

Needs header:

```
Authorization: Bearer <admin-token>
```

Rules:

1. The same token checks as `/api/auth/me` apply. Missing or bad token → `401`.
2. Load the user from the database and check the **database role**. If the role is not `admin`, return `403`.
   Do not trust the `role` field inside the token. A normal user can create a token-shaped string that claims `"role": "admin"`, but it must still get `403`.
3. For an admin, return `200` with every user, sorted by `id` ascending, and without password data:

```json
{
  "users": [
    {
      "id": 1,
      "name": "Admin User",
      "email": "admin@example.com",
      "role": "admin",
      "created_at": "2026-01-01T09:00:00.000Z"
    },
    {
      "id": 2,
      "name": "Asha Rao",
      "email": "asha@example.com",
      "role": "user",
      "created_at": "2026-01-01T10:00:00.000Z"
    }
  ]
}
```

Example (Git Bash):

```bash
ADMIN_TOKEN=$(curl -s -X POST http://localhost:3000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@example.com","password":"Admin@12345"}' \
  | python -c "import sys, json; print(json.load(sys.stdin)['token'])")

curl -i http://localhost:3000/api/admin/users -H "Authorization: Bearer $ADMIN_TOKEN"
```

For FastAPI, change the port to `8000`. If you changed the admin values in `.env`, use those values in the login body.

---

## 8. Which files to edit

Only edit the files marked `TODO`. The stubs are simple on purpose: short hints, imports already there, and the response line shown as a comment. Section 2 has the [full file-by-file guide](#file-by-file-guide) if you need to know what any other file does.

### Express (`express/src/`)

| Layer | File | What to do |
| --- | --- | --- |
| Routes | `routes/authRoutes.js`, `routes/adminRoutes.js` | Uncomment the example route block, or write the same routes. The router is already mounted at `/api/auth` and `/api/admin`. |
| Controllers | `controllers/authController.js`, `controllers/adminController.js` | Write `register`, `login`, `me`, and `listUsers`. |
| Auth checks | `middleware/authMiddleware.js` | Write `authenticate` (checks the Bearer token and loads `req.user`) and `requireAdmin` (checks `req.user.role`). |
| Views | `views/userView.js` | Write `presentUser` (returns one safe user object) and `presentUserList` (returns `{ users: [...] }`). |

Already done for you: `app.js`, `server.js`, `config.js`, `db/database.js`, `models/userModel.js`, `utils/password.js`, `utils/token.js`, `routes/index.js`.

### FastAPI (`fastapi/app/`)

| Layer | File | What to do |
| --- | --- | --- |
| Routes | `routes/auth_routes.py`, `routes/admin_routes.py` | Uncomment the example route block, or define the same routes. The routers are already mounted at `/api/auth` and `/api/admin`. |
| Controllers | `controllers/auth_controller.py`, `controllers/admin_controller.py` | Write `register`, `login`, `me`, and `list_users`. |
| Auth checks | `middleware/auth_dependencies.py` | Write `get_current_user` (checks the Bearer token and loads the user from the database) and `require_admin` (checks the current database role). FastAPI calls these "dependencies"; they do the same job as middleware. |
| Views | `views/user_view.py` | Write `present_user` (returns one safe user dict) and `present_user_list` (returns `{"users": [...]}`). |

Already done for you: `main.py`, `config.py`, `database.py`, `models/user_model.py`, `models/user.py` (request models), `utils/security.py`.

### Tips

- **Register:** use the model and the password helper. Return only the view output.
- **Login:** use the token helper. Use one generic error message for a wrong email and a wrong password.
- **Me / Admin:** `authenticate` / `get_current_user` should load the user from the database. That is how the role check uses the current database role, not the token claim.
- **Express:** each stub already has `try { ... } catch (err) { next(err); }`. Write your code inside `try`; the existing error handler takes care of `next(err)`. Start with `const body = req.body || {};`.
- **FastAPI:** missing fields or wrong JSON types already return `422` with an `error` string because of the handler in `main.py`. Raise `HTTPException(status_code=..., detail="...")` for other errors; it becomes `{"error": "..."}`. Import `jwt` and catch `jwt.PyJWTError` around `decode_access_token`.
- Do not edit the tests, the workflows, or the already-complete helper files to make a test pass. Fix your app code instead.

---

## 9. Run the tests locally

The tests are the driver code. They call your API over HTTP, like a real client. Read a failing test to see the exact expected behavior.

Every test area runs on its own. In CI, each area is a separate job with its own name.

| Test area | Express command (inside `express/`) | FastAPI command (inside `fastapi/`, venv active) | CI job name (Express / FastAPI) |
| --- | --- | --- | --- |
| Health | `npm test -- tests/health.test.js` | `python -m pytest tests/test_health.py -q` | `Express - health` / `FastAPI - health` |
| Register | `npm test -- tests/register.test.js` | `python -m pytest tests/test_register.py -q` | `Express - register` / `FastAPI - register` |
| Login | `npm test -- tests/login.test.js` | `python -m pytest tests/test_login.py -q` | `Express - login` / `FastAPI - login` |
| Me (authentication) | `npm test -- tests/me.test.js` | `python -m pytest tests/test_me.py -q` | `Express - me (authentication)` / `FastAPI - me (authentication)` |
| Admin (authorization) | `npm test -- tests/admin.test.js` | `python -m pytest tests/test_admin.py -q` | `Express - admin (authorization)` / `FastAPI - admin (authorization)` |

Run all areas at once:

```bash
# inside express/
npm test

# inside fastapi/ with the virtual environment active
python -m pytest -q
```

### What each test area checks

- **health:** `GET /health` returns `200` and `{"status": "ok"}`.
- **register:** creates a user; returns only public fields; trims name; lowercases email; ignores `role: "admin"`; rejects duplicate email with `409`; rejects 12 bad inputs with `422`; stores a bcrypt hash in the database, not the plain password.
- **login:** returns a JWT and the public user; accepts email case/spacing changes; rejects wrong password and unknown email with the same `401` error; rejects missing fields with `422`; checks the JWT claims and lifetime.
- **me:** returns the current user for a valid token; returns `401` for a missing header, a malformed header, a non-JWT token, a token with the wrong secret, an expired token, a valid token for a user that does not exist, and a tampered token.
- **admin:** returns `401` without a valid token; returns `403` for a normal user and for a forged token that claims `admin`; returns `200` for the seeded admin with all users sorted by id and no password fields.

### Expected result on a fresh fork

Right after you fork the repository, before you write any code:

- `health` passes (1 test);
- the other areas fail with `404` (the routes are not connected yet) — 24 tests.

After you connect the routes but before you write the logic, the same 24 tests fail with `501` (not implemented). That is normal. Each area turns green as you finish it.

### Try every route against a running server (smoke test)

The commands above (`npm test` / `pytest`) call your app directly, so they do **not** need a running server. The smoke test is different: it sends real HTTP requests to a server you started. Use it to see all five endpoints work together. It is short: one request per route, with a plain PASS/FAIL printout.

Run this **after** implementing the routes. On the fresh stubs the health check passes and the other checks fail with `404`, which is expected.

**Option A: Postman (no commands to remember)**

1. Open Postman → **Import** → choose `postman/Ujjwalit-Auth-API.postman_collection.json`.
2. Select the imported collection, open the **Variables** tab, and set `baseUrl`:
   - Express: `http://localhost:3000`
   - FastAPI: `http://localhost:8000`
3. Start your server in another terminal (`npm start` or the `uvicorn` command from section 6).
4. Click **Run** on the collection. The nine requests run in order: health, register, duplicate register, login, me, me without a token, admin as a normal user, admin login, admin users. The login requests save their tokens into the collection variables automatically.

If you changed the admin values in `.env`, update the `adminEmail` and `adminPassword` collection variables too.

**Option B: one command, no Postman**

From the repository root, with the server already running:

```bash
# Express (Node 20+; no npm install needed for this script)
node scripts/smoke-test.js http://localhost:3000

# FastAPI (Python 3 standard library; no pip install needed)
python scripts/smoke_test.py http://localhost:8000
```

Both scripts print the same checks. Use whichever language you already have. They use a random email, so you can run them again. If you changed the admin values in `.env`, add `--admin-email=... --admin-password=...` (Node) or `--admin-email ... --admin-password ...` (Python).

Expected result after a complete implementation: **11/11 checks passed** for the script, and all nine requests green in Postman. The checks are: health works, register returns only public fields, a duplicate email returns `409`, login returns a token, `me` works with a token and returns `401` without one, a normal user gets `403` on the admin route, and the seeded admin can list users.

---

## 10. Commit and push only your folder

Use Git from the root of your fork (the folder that contains `express/` and `fastapi/`).

**If you chose Express:**

```bash
git status
git add express
git diff --cached --name-only
git commit -m "Implement authentication and authorization with Express"
git push -u origin main
```

**If you chose FastAPI:**

```bash
git status
git add fastapi
git diff --cached --name-only
git commit -m "Implement authentication and authorization with FastAPI"
git push -u origin main
```

Check the output of `git diff --cached --name-only`. It must list files from **only one** folder. The example commands always add the chosen folder only, even if the other folder has changes.

If you already staged both folders by mistake:

```bash
git reset
git add express          # or: git add fastapi
git status
```

`git reset` (with no arguments) unstages files. It does not delete your work.

If this is your first push and Git asks for your identity:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Then commit and push again.

---

## 11. CI: tests on every push

Each folder has its own GitHub Actions workflow:

- `.github/workflows/ci-cd-express.yml` runs on a push to any branch only when files in `express/` (or that workflow file) change.
- `.github/workflows/ci-cd-fastapi.yml` runs on a push to any branch only when files in `fastapi/` (or that workflow file) change.

When you push only your chosen folder, only that folder's workflow runs. The other one does not run.

Each test job starts its own MongoDB service in GitHub Actions, so you do not need to add a database secret for tests.

Inside the workflow, each test area is a separate job, in this order:

1. `test-health` → job name `Express - health` or `FastAPI - health`
2. `test-register` → job name `Express - register` or `FastAPI - register`
3. `test-login` → job name `Express - login` or `FastAPI - login`
4. `test-me` → job name `Express - me (authentication)` or `FastAPI - me (authentication)`
5. `test-admin` → job name `Express - admin (authorization)` or `FastAPI - admin (authorization)`
6. `deploy` → job name `Express - deploy to Render` or `FastAPI - deploy to Render`

The test jobs run in parallel. Each test job is separate, so a red `Express - login` job tells you exactly which test file failed. Open that job and read the failing test line.

How to see the results:

1. Open your fork on GitHub.
2. Click the **Actions** tab.
3. Click the latest workflow run.
4. Check the job list on the left.

The `deploy` job waits for all five test jobs. It runs only on a push to `main` (or a manual run on `main`). It is skipped on pull requests and on pushes to other branches.

Pull requests also run the test jobs for the changed folder. You do not need to open a pull request to Ujjwalit's repository.

---

## 12. Deploy (CD) on Render

The workflow uses **Render** as the example host because it can run both Node and Python web services. You need a Render account and a Render Web Service connected to **your fork**.

The `deploy` job triggers a Render deploy only after all five test jobs pass. It uses a Render **deploy hook URL** stored as a GitHub secret in **your fork**.

> GitHub secrets are not copied into forks. You must add your own deploy hook secret in your fork. Without it, the deploy job fails with a clear message, while the test jobs still show their results.

### 12.1 Create the Render Web Service

1. Go to <https://dashboard.render.com> and sign in (or sign up with GitHub).
2. Click **New +** → **Web Service**.
3. Connect your GitHub account if asked, then choose **your fork** of this repository.
4. Fill the form:

| Field | If you chose Express | If you chose FastAPI |
| --- | --- | --- |
| Name | e.g. `auth-api-<your-name>` | e.g. `auth-api-<your-name>` |
| Root Directory | `express` | `fastapi` |
| Runtime / Language | Node | Python 3 |
| Build Command | `npm ci` | `pip install -r requirements.txt` |
| Start Command | `npm start` | `uvicorn app.main:app --host 0.0.0.0 --port $PORT` |
| Instance Type | Free (if available on your account) | Free (if available on your account) |

The `.node-version` and `.python-version` files in each folder tell Render which language version to use.

5. Add environment variables in the **Environment Variables** section. Add at least:

| Key | Value |
| --- | --- |
| `JWT_SECRET` | A long random string (32+ characters). Do not use the example value. |
| `ADMIN_NAME` | Your admin display name, e.g. `Admin User` |
| `ADMIN_EMAIL` | Your admin login email for the deployed app |
| `ADMIN_PASSWORD` | A strong admin password |
| `MONGODB_URI` | Connection string for a hosted MongoDB, e.g. MongoDB Atlas `mongodb+srv://...` |
| `MONGODB_DB` | Database name for the deployed app, e.g. `ujjwalit_auth` |

Do not use `mongodb://localhost:27017` on Render: the web service has no local MongoDB server. Use a hosted MongoDB and keep its credentials in environment variables, not in code. Optional variable: `JWT_EXPIRES_IN_SECONDS` (default `3600`). Do not set `PORT`; Render provides it automatically.

6. In **Advanced** (or the service settings after creation), set **Auto-Deploy** to **Off**. The GitHub Actions deploy job will trigger deploys after tests pass, so Render should not deploy on its own.
7. Click **Create Web Service** and wait for the first deploy to finish. It should say **Live**.
8. Open the service URL shown at the top of the Render page. It looks like `https://<your-service>.onrender.com`. Check:

```bash
curl https://<your-service>.onrender.com/health
```

Expected output:

```json
{"status":"ok"}
```

### 12.2 Add the deploy hook secret to your fork

1. In Render, open your service → **Settings** → **Deploy Hook**. Copy the deploy hook URL and keep it private.
2. In your GitHub fork, go to **Settings** → **Secrets and variables** → **Actions**.
3. Click **New repository secret**.
4. Name: `RENDER_DEPLOY_HOOK_URL`
5. Value: the deploy hook URL from Render.
6. Click **Add secret**.

### 12.3 Trigger CD

The deploy job runs on every push to `main` after the tests pass. Make any small change in your chosen folder (for example, a comment), then commit and push:

```bash
git add express          # or: git add fastapi
git commit -m "Trigger deploy after tests"
git push
```

You can also run it manually:

1. Open your fork → **Actions**.
2. Click the workflow for your stack (`Express CI/CD` or `FastAPI CI/CD`).
3. Click **Run workflow**, choose branch `main`, and click **Run workflow**.

What happens next:

1. The five test jobs run.
2. If all five pass, the `deploy` job calls your Render deploy hook.
3. Render starts a new deploy of the latest `main` commit. This takes a few minutes.
4. When Render says **Live**, test `/health` again.

If the `deploy` job fails with `Missing deploy secret`, add `RENDER_DEPLOY_HOOK_URL` as shown in section 12.2.

### Good to know about Render's free tier

- A free web service sleeps after about 15 minutes without traffic. The next request can take up to about a minute to wake it.
- Users live in MongoDB, not on Render's disk, so restarts and deploys do not reset them. Make sure `MONGODB_URI` points to a hosted database (see section 15).
- If you use another host, replace the **Trigger Render deploy** step in your chosen workflow with that host's deploy command, and store its secret with the name that step expects. The test jobs do not change.

---

## 13. Final step: send the links in the WhatsApp group

Do this **after** everything else is done:

- all five test jobs are green in **Actions**;
- the deploy job is green;
- Render says **Live**;
- `https://<your-service>.onrender.com/health` returns `{"status":"ok"}`.

Then send the links in the WhatsApp group. Copy this template and replace the placeholders:

```text
Hello team,

I have completed the backend authentication task.

Stack: Express
Repository: https://github.com/<your-username>/<repo-name>
Live API: https://<your-service>.onrender.com
Health check: https://<your-service>.onrender.com/health
```

For FastAPI, change `Stack: Express` to `Stack: FastAPI`.

Notes:

- This WhatsApp step is a manual step. The deploy workflow prints a reminder in the Actions log, but it does not post to WhatsApp.
- An automatic group post would need a WhatsApp bot or business account, which is not part of this starter.
- Send the links only after the live health check works.
- The repository link should be your fork, not the Ujjwalit starter link.

---

## 14. Common errors and fixes

### PowerShell: running scripts is disabled

Error while activating the FastAPI virtual environment:

```text
.venv\Scripts\Activate.ps1 cannot be loaded because running scripts is disabled on this system.
```

Pick one fix.

**Fix A — allow local scripts for your user (one time):**

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

Close PowerShell, open it again, go to `fastapi/`, and run `.venv\Scripts\Activate.ps1`. `RemoteSigned` lets local scripts run. Scripts downloaded from the internet still need a signature.

**Fix B — do not activate the environment at all.** Run the venv's Python directly from `fastapi/`:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
.venv\Scripts\python.exe -m pytest -q
```

**Fix C — use Git Bash or Command Prompt:**

```bash
# Git Bash, inside fastapi/
source .venv/Scripts/activate
```

```bat
:: Command Prompt, inside fastapi/
.venv\Scripts\activate.bat
```

### Change the remote URL to your fork and push

Use this when:

- `git clone` was run on the Ujjwalit repository, not your fork;
- `git push` says `Permission denied` or `403`;
- you created a new GitHub repository and need to point `origin` to your URL.

Check the current remote:

```bash
git remote -v
```

If `origin` is not your fork, change it (run from the repository root):

```bash
git remote set-url origin https://github.com/<your-username>/<repo-name>.git
```

Or, if there is no `origin` yet:

```bash
git remote add origin https://github.com/<your-username>/<repo-name>.git
```

Verify, then push:

```bash
git remote -v
git branch -M main
git push -u origin main
```

`git remote -v` must now show your username in both lines. The Ujjwalit repository URL must not be your `origin`.

If you created a brand-new empty GitHub repository and copied this folder into it without Git history:

```bash
git init
git branch -M main
git add .
git commit -m "Add backend authentication task"
git remote add origin https://github.com/<your-username>/<repo-name>.git
git push -u origin main
```

Do not push to Ujjwalit's repository. If you do not own the URL, the push fails with `403` — change `origin` to your fork as shown above.

### Git says "Support for password authentication was removed"

Use one of these:

- Sign in with GitHub CLI, which can store credentials for Git:

```bash
gh auth login
gh auth setup-git
```

Then push again with `git push -u origin main`.

- Or install Git Credential Manager / GitHub Desktop and sign in there.

Do not type your GitHub account password into the Git password prompt. It no longer works.

### Git push is rejected: "fetch first" / "non-fast-forward"

Your fork has commits that your local copy does not have (for example, a README edit on GitHub). Pull them and put your commits on top:

```bash
git pull --rebase origin main
git push -u origin main
```

If Git reports a conflict, open the listed file, keep the correct lines, save, and run:

```bash
git add <the-file-you-fixed>
git rebase --continue
git push -u origin main
```

### "Author identity unknown" when committing

Git needs your name and email once:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Then run the commit and push again.

### "Please tell me who you are" / "src refspec main does not match any"

You have no commit on `main`, or your branch has a different name. Run:

```bash
git branch -M main
git add express          # or: git add fastapi
git commit -m "Implement the task"
git push -u origin main
```

### I staged or changed both folders by mistake

See what changed:

```bash
git status
```

Unstage everything, then add only your folder:

```bash
git reset
git add express          # or: git add fastapi
git diff --cached --name-only
```

If the other folder has uncommitted changes that you do not want, restore it. **This deletes uncommitted changes in that folder**, so only run it for the folder you did not choose:

```bash
git restore express      # if you chose FastAPI
# or
git restore fastapi      # if you chose Express
```

You can also discard staged changes and restore in one step for the folder you did not choose:

```bash
git restore --staged --worktree express   # if you chose FastAPI
```

### Tests fail with 404 on a fresh fork

The routes are not connected yet. That is expected. Uncomment the example route block in your chosen route files (section 8), then run the tests again. The failures should change to `501`.

### Tests fail with 501

The route is connected, but the controller (or middleware/dependency) still has the stub response. Replace the `501` stub with the real logic. Read the failing test for the exact expected behavior.

### Tests fail with 401 after I implemented login and me

Check these common causes:

- The `Authorization` header must be `Bearer <token>` (one space, capital `B`).
- In login, use `signToken(user)` / `create_access_token(user)` with the **database user row**, not the response view.
- In `authenticate` / `get_current_user`, load the user from the database with the id from `payload.sub`. Do not use the token payload as the user object.
- Make sure `JWT_SECRET` is the same when you sign and verify. Tests set their own value, so do not hard-code a secret in your code.

### Tests fail with 403 for admin

- Log in as the seeded admin. In tests, the admin email is `admin@example.com` and the password is `Admin@12345` (test settings, not your `.env`).
- Check that you did not accidentally pass `role: "admin"` from the register request. Registration must always create `"user"`.
- Check that `requireAdmin` / `require_admin` reads `role` from the database user, not from the token payload.

### "running scripts is disabled" in npm or `npm.ps1`

This is the same PowerShell policy issue. Either switch to Command Prompt or Git Bash, or run the fix in the powershell section above. You can also run the commands without `npm.ps1`; for example use `npm.cmd install`.

### `python` is not found, or opens the Microsoft Store

On Windows, try `py` instead of `python`:

```powershell
py -m venv .venv
```

If `py` works, use `py` for the setup commands. After activation, `python` points to the venv and works normally.

### `pytest` or `uvicorn` is not recognized

The virtual environment is not active, or dependencies are not installed. From `fastapi/`:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.venv\Scripts\python.exe -m pytest -q
.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
```

Or activate the venv first (section 6) and run `python -m pytest -q`.

### Tests or the server say "Could not connect to MongoDB"

MongoDB must be running on `localhost:27017`. On Windows, open **Services**, find **MongoDB**, and click **Start**. Or run `mongod` in a terminal. If MongoDB is elsewhere, set `MONGODB_URI` in your `.env` to the correct connection string. CI starts its own MongoDB, so this error is local only.

### `npm test` says a module is missing

Run `npm install` inside `express/` first. Make sure your terminal is in the `express/` folder, not the repository root.

### Port already in use (`EADDRINUSE` or "address already in use")

Another server is already running on that port. Either stop it (close the other terminal) or use another port.

Express, Git Bash:

```bash
PORT=3001 npm start
```

Express, PowerShell:

```powershell
$env:PORT=3001
npm start
```

FastAPI:

```bash
uvicorn app.main:app --reload --port 8001
```

If you use another port, use it in your curl commands too.

### `curl` in PowerShell shows a weird error or returns an object

In Windows PowerShell, `curl` is an alias for `Invoke-WebRequest`, not the real curl. Use `curl.exe` instead:

```powershell
curl.exe -i http://localhost:3000/health
```

In Git Bash, `curl` works normally.

### Git Bash: `curl` examples with `$TOKEN` do not work in PowerShell

The `TOKEN=$(...)` examples are for Git Bash, macOS, and Linux. In PowerShell, run the login request, copy the token text from the JSON response, and paste it into the next command:

```powershell
curl.exe -i http://localhost:3000/api/auth/me -H "Authorization: Bearer PASTE_TOKEN_HERE"
```

### CI workflow did not run after my push

- Check that your push contains a commit that changes files inside `express/` (for Express) or `fastapi/` (for FastAPI). Changes only to the README do not trigger either workflow.
- Open your fork → **Actions**. A workflow that did not run is not listed there; check that the files reached GitHub with `git log --stat -1` and `git status`.
- If you pushed to a branch other than `main`, the test jobs still run, but the `deploy` job is skipped. Merge or push to `main` to deploy.

### CI runs the other workflow too

You changed files in both folders. The workflow for the unchanged stack runs because its files changed too, and it fails on the empty stubs. Unstage or restore the folder you did not choose (see the earlier section), commit, and push again. The old red run stays in the history, but the newest run should show only your stack.

### Deploy job fails with "Missing deploy secret"

Add the `RENDER_DEPLOY_HOOK_URL` secret in **your fork** (section 12.2). Secrets from another repository are never copied. Then push again or run the workflow manually.

### Deploy job is green, but the Render deploy failed

The deploy hook only asks Render to start a deploy. Open the Render dashboard and read the deploy log. Common causes:

- wrong Root Directory (it must be `express` or `fastapi`);
- wrong Build Command or Start Command (copy them from section 12.1);
- missing environment variables;
- the port in your start command does not use `$PORT`.

### The live URL is slow on the first request

Render's free service sleeps when it is idle. The first request can take up to about a minute. Open `/health` once to wake it, then send the link. If you redeployed, check that `MONGODB_URI` still points to your hosted database.

### `cp: command not found` on Windows PowerShell

Use `Copy-Item`:

```powershell
Copy-Item .env.example .env
```

---

## 15. Database choices (MongoDB and PostgreSQL)

You may have learned MERN, PERN, FastAPI + MongoDB, or FastAPI + PostgreSQL. This assessment does **not** force a database. The starter uses **MongoDB** because it matches the MERN / FastAPI + Mongo paths. PostgreSQL is provided only as a commented config example. You do not need to change any database code to finish the task.

### MongoDB (active default — no action needed)

1. Start MongoDB locally on `localhost:27017` (or set `MONGODB_URI` in `.env` to your MongoDB Atlas connection string).
2. Copy `.env.example` to `.env`. These lines are already active:

```dotenv
MONGODB_URI=mongodb://localhost:27017
MONGODB_DB=ujjwalit_auth
```

3. Start the app. On first start it creates the `users` collection, a unique index on `email`, and the seeded admin user (`admin@example.com` / `Admin@12345` unless you changed `.env`).
4. Tests use their own temporary MongoDB database (`tests/helpers.js` for Express, `tests/conftest.py` for FastAPI) and remove it afterwards. They never touch your app database.
5. On Render, use a hosted MongoDB URI. `mongodb://localhost:27017` will not work there.

Setup notes are in the comments at the top of `express/src/models/userModel.js` and `fastapi/app/models/user_model.py`.

### If you are using PostgreSQL

PostgreSQL is **optional practice**, not the default path. The `.env.example` files deliberately keep MongoDB active and `DATABASE_URL` commented so the starter works for everyone. If you choose PostgreSQL, change only your copied `.env` and your own code — do not rewrite the supplied tests to make them pass.

> **Before you switch:** the provided GitHub Actions workflows start a MongoDB service, not PostgreSQL. The five test files stay the same, but they exercise whatever database your app code uses. A PostgreSQL version will fail locally and in CI unless a PostgreSQL database is reachable at `DATABASE_URL`. Keep the submitted assessment on MongoDB unless you also configure PostgreSQL in CI (see "Tests and CI" below).

#### Step P1: Create a database and set `DATABASE_URL`

For a local PostgreSQL server, create a database once:

```bash
psql -U postgres -c "CREATE DATABASE ujjwalit_auth;"
```

In your copied `express/.env` or `fastapi/.env`, comment the MongoDB lines and uncomment/edit `DATABASE_URL`:

```dotenv
# MONGODB_URI=mongodb://localhost:27017
# MONGODB_DB=ujjwalit_auth
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/ujjwalit_auth
```

For a hosted database (Render Postgres, Neon, Supabase, etc.), copy its connection string. Hosted databases usually need SSL, for example `postgresql://USER:PASSWORD@HOST:5432/DB?sslmode=require`.

Create the table once (psql, a migration, or an init function):

```sql
CREATE TABLE IF NOT EXISTS users (
  id SERIAL PRIMARY KEY,
  name TEXT NOT NULL,
  email TEXT NOT NULL UNIQUE,
  password_hash TEXT NOT NULL,
  role TEXT NOT NULL DEFAULT 'user' CHECK (role IN ('user', 'admin')),
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
```

#### Step P2: Express (`express/`)

1. Install the driver: `cd express && npm install pg`. Commit `package.json` and `package-lock.json` if you add it.
2. Replace `src/db/database.js` with a `pg.Pool`. Start with this shape:

```js
const { Pool } = require("pg");

const pool = new Pool({
  connectionString: process.env.DATABASE_URL,
  ssl: process.env.NODE_ENV === "production" ? { rejectUnauthorized: false } : false,
});

module.exports = { pool };
```

3. Rewrite `src/models/userModel.js` to call `pool.query(...)` while keeping the same exported function names (`findById`, `findByEmail`, `create`, `listAll`). PostgreSQL uses `$1`, `$2` placeholders and `RETURNING *` for inserts:

```js
const { rows } = await pool.query("SELECT * FROM users WHERE email = $1", [email]);
return rows[0] || null;
```

4. Seed the admin user in your startup code with `hashPasswordSync` from `src/utils/password.js` and `ON CONFLICT (email) DO NOTHING`, so two servers starting together cannot create duplicates.
5. Never return `password_hash`: keep using `src/views/userView.js`.
6. Start with the same command (`npm start`). The local URLs stay `http://localhost:3000/health` and `http://localhost:3000/api/...`.

#### Step P3: FastAPI (`fastapi/`)

1. Install the driver: `cd fastapi && pip install "psycopg[binary]"`. Add it to `requirements.txt` if you want CI to install it too.
2. Replace the MongoDB `get_db` in `app/database.py` with a PostgreSQL connection. Use `os.environ["DATABASE_URL"]`; `.env` is loaded by `app/config.py`:

```python
import os

import psycopg
from psycopg.rows import dict_row


def get_db():
    with psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row) as connection:
        yield connection
```

3. Rewrite `app/models/user_model.py` to use `db.execute(...)` with `%s` placeholders. Keep the same function names (`find_user_by_id`, `find_user_by_email`, `create_user`, `list_users`) and return dictionaries with the same public shape.
4. Seed the admin user with `hash_password` from `app/utils/security.py`. Use `ON CONFLICT (email) DO NOTHING`.
5. Never return `password_hash`: keep using `app/views/user_view.py`.
6. Start with the same `uvicorn` command. The local URLs stay `http://localhost:8000/health`, `http://localhost:8000/docs`, and `http://localhost:8000/api/...`.

#### Tests and CI when using PostgreSQL

- **Do not edit the five supplied test files.** They define the required behavior for either database.
- The shipped workflows start only MongoDB. To run a PostgreSQL version in CI, edit **your fork's** workflow: add a `services.postgres` block (for example `postgres:16` on port `5432` with `POSTGRES_DB=ujjwalit_auth` and a test password) and set `DATABASE_URL` for the test jobs. Locally, just set it in `.env`.
- Tests create unique data through the API. If you add a cleanup/drop step in your own helpers, point it at the PostgreSQL test database, not someone's real data.
- Render needs `DATABASE_URL` as a **hosted** connection string. A `localhost` URL will not work there.
- Never commit a real password. Keep it in `.env` locally and in GitHub/Render environment variables. `.gitignore` already excludes `.env`.

---

## 16. Rules and submission checklist

### Rules

- Work in your own fork. Do not try to get write access to the Ujjwalit repository.
- Edit only one chosen folder (`express/` or `fastapi/`).
- Do not edit tests or remove test cases to make CI pass.
- Do not commit `.env`, database files, `node_modules`, or `.venv`.
- You may read the tests and the helper files. They are part of the task.
- Use the provided password and token helpers.

### Checklist

- [ ] I chose Express **or** FastAPI, and my git changes are only in that folder.
- [ ] MongoDB is running locally.
- [ ] All five test areas pass locally.
- [ ] I tried the smoke test (Postman or script) against my running server.
- [ ] My changes are committed and pushed to `main` in my fork.
- [ ] In GitHub **Actions**, all five test jobs are green.
- [ ] My Render Web Service is **Live**.
- [ ] I added `RENDER_DEPLOY_HOOK_URL` in my fork's Actions secrets.
- [ ] The `deploy` job is green.
- [ ] `https://<your-service>.onrender.com/health` returns `{"status":"ok"}`.
- [ ] I sent my repository link, live API link, and stack in the WhatsApp group.
