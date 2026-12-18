# Maintainer notes (Ujjwalit team only)

This file is for the team that publishes the starter repository. Candidates only need `README.md`.

## What this repo contains

- `README.md` — the candidate guide: fork, choose one stack, run, implement, test, push, deploy, and send links in WhatsApp.
- `express/` — Node.js + Express + MongoDB starter with stubs and 25 tests.
- `fastapi/` — Python + FastAPI + MongoDB starter with the same API and the same 25 tests.
- `scripts/` — small smoke test for a running server (Node or Python, no extra packages).
- `postman/` — importable collection that tries every route in order.
- `.github/workflows/ci-cd-express.yml` — Express tests (5 separate jobs) and a deploy job.
- `.github/workflows/ci-cd-fastapi.yml` — FastAPI tests (5 separate jobs) and a deploy job.

Both stacks build the same four endpoints:

| Method | Path | Access |
| --- | --- | --- |
| `GET` | `/health` | Public (already complete) |
| `POST` | `/api/auth/register` | Public |
| `POST` | `/api/auth/login` | Public |
| `GET` | `/api/auth/me` | Any valid user token |
| `GET` | `/api/admin/users` | Admin token only |

## Test checks done before handoff

- Fresh stubs: 1 health test passes, 24 tests fail in each stack (404, then 501 after connecting routes). This is expected for candidates.
- A temporary complete implementation (not included in the repo) passed 25/25 tests in Express and 25/25 tests in FastAPI. Each test file was also run as its own command, like the CI jobs.
- Files in the candidate folder do not contain that complete implementation. Do not add a solution to this repo.

## Publish the starter repository

1. Create an empty **public** repository in the Ujjwalit organization. Example name: `backend-auth-starter`.
2. This folder is a local Git repository with two commits on `main`, and `origin` is already set to `https://github.com/Ujjwalit-Co/Authenthication-Authorization_Test1.git`. Check it and push:

```bash
git remote -v
git push -u origin main
```

If the repository name changes, use `git remote set-url origin https://github.com/Ujjwalit-Co/<repo-name>.git` before pushing.

Check that `express/node_modules`, `fastapi/.venv`, `.env` files, and database files are not pushed. The root `.gitignore` excludes them.

3. Optional: in the GitHub repository, open **Settings → General → Template repository**. Candidates still fork normally; this only adds a "Use this template" button.
4. Send candidates the repository URL and tell them to **fork** it.

## How to stop candidates from pushing to the Ujjwalit repo

Repo files cannot block a push by themselves. Use GitHub permissions:

- Keep the starter repository under the Ujjwalit organization or your account. Do not add candidates as collaborators.
- A public repository lets anyone read and fork it, but only users with write access can push to it. A candidate who tries to push to the starter gets `403`, which is the intended result.
- To protect `main` from accidental pushes by team members too, open **Settings → Rules → Rulesets → New ruleset → New branch ruleset**:
  - target `main`;
  - enable **Restrict updates** (block direct pushes) if you want changes to go through pull requests;
  - keep the organization owners as bypass actors if needed.
- Pull requests opened by candidates against the starter do not grant write access. Review or close them as you prefer. Candidates do not need to open a pull request; their own fork and Actions run are enough.

## CI and branch behavior

- Each workflow has path filters: the Express workflow runs only when `express/**` or its own workflow file changes; the FastAPI workflow does the same for `fastapi/**`.
- Candidates are told to commit only their chosen folder. If they push only `express/`, only the Express workflow runs, so the empty FastAPI stubs do not fail their run.
- Each test area is a separate job:

| Job (same name in both workflows, with the stack prefix) | Test file |
| --- | --- |
| `test-health` | `tests/health.test.js` / `tests/test_health.py` |
| `test-register` | `tests/register.test.js` / `tests/test_register.py` |
| `test-login` | `tests/login.test.js` / `tests/test_login.py` |
| `test-me` | `tests/me.test.js` / `tests/test_me.py` |
| `test-admin` | `tests/admin.test.js` / `tests/test_admin.py` |

- Job display names are `Express - register`, `FastAPI - register`, and so on, so a failing job shows the failing test area.
- Push and pull-request events run the test jobs on any branch. The `deploy` job needs all five test jobs and runs only on a push to `main` or a manual run on `main`; it is skipped on pull requests and on other branches.
- Workflows run on Node 22 and Python 3.12. The Express test job uses `npm ci` with the committed `package-lock.json`. The FastAPI job installs `requirements-dev.txt`.

## Deploy (CD) setup each candidate needs

The workflows use Render as the example host:

1. Each candidate creates a Render Web Service from their own fork, with Root Directory `express` or `fastapi`, the build/start commands in `README.md`, and their own environment variables.
2. Each candidate turns Render Auto-Deploy off and copies their service's Deploy Hook URL into their fork as the Actions secret `RENDER_DEPLOY_HOOK_URL`.
3. A push to `main` runs the tests. If all five pass, the deploy job calls the deploy hook.

Things to know:

- Forked repositories do not inherit Actions secrets. That is why each candidate adds their own secret. Until they do, the deploy job fails with a clear "Missing deploy secret" message; the test jobs still report their result.
- The deploy job only triggers Render. It does not wait for Render to finish or run a live smoke test. The candidate checks `/health` after Render says **Live**.
- Render's free service sleeps after idle time. Data lives in a hosted MongoDB (or PostgreSQL, if changed), not on Render's disk. A `localhost` database URI will not work on Render. Setup notes are in the model files.
- If you prefer another host, edit the `Trigger Render deploy` step in both workflows and update the README and secret name. The test jobs do not depend on the host.

## WhatsApp notification

The final notification is a manual step for the candidate:

- `README.md` section 13 gives the exact message template and says to send it only after `/health` works on the live URL.
- The deploy job prints a reminder in its log.
- There is no automatic WhatsApp group posting in this repo. WhatsApp has no simple official API for posting into an arbitrary group. Official WhatsApp Business APIs send approved template messages to phone numbers, and a group bot needs extra setup and access. If automatic posting is required later, it needs a WhatsApp Business provider/bot, group setup, and a secret in each candidate's repo. That is a separate integration.

## Data flow summary for review

- On first start, the app creates the `users` table and seeds one admin user from `ADMIN_NAME`, `ADMIN_EMAIL`, `ADMIN_PASSWORD`.
- Registration hashes passwords with bcrypt and always stores role `user`, even if the client sends another role.
- Login verifies the bcrypt hash and returns an HS256 JWT from the provided helper (default lifetime 3600 seconds).
- Auth guards verify the token, load the current user from the database, and reject missing/deleted users. The admin guard checks the database role, not the token claim.
- Test runs use temporary MongoDB databases and their own test secrets; they do not touch `.env` or the local app database.
- Each CI test job starts a MongoDB 7 service container on port 27017, so forks do not need their own database for tests.
