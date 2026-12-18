"""Simple smoke test for a RUNNING auth API (Express or FastAPI).

Uses only the Python standard library. No pip install needed.

Usage from the repository root:
    python scripts/smoke_test.py http://localhost:3000       # Express
    python scripts/smoke_test.py http://localhost:8000       # FastAPI

Optional, only if you changed the admin values in .env:
    python scripts/smoke_test.py http://localhost:8000 --admin-email me@example.com --admin-password MyPassword

It tries every route once and prints PASS or FAIL. It uses a random email,
so you can run it as many times as you like. Do not run it against production.
"""

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request

passed = 0
total = 0


def call(base_url, method, path, body=None, token=None):
    """Send one JSON request. Return (status, parsed body), also for errors."""
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    data = json.dumps(body).encode("utf-8") if body is not None else None
    request = urllib.request.Request(
        f"{base_url}{path}", data=data, headers=headers, method=method
    )
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            return response.status, json.loads(response.read().decode("utf-8") or "{}")
    except urllib.error.HTTPError as error:
        raw = error.read().decode("utf-8")
        try:
            return error.code, json.loads(raw or "{}")
        except json.JSONDecodeError:
            return error.code, {"raw": raw}


def check(name, ok, detail):
    global passed, total
    total += 1
    if ok:
        passed += 1
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + ("" if ok else f"  -> {detail}"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base_url", nargs="?", default="http://localhost:3000")
    parser.add_argument("--admin-email", default=os.getenv("ADMIN_EMAIL", "admin@example.com"))
    parser.add_argument("--admin-password", default=os.getenv("ADMIN_PASSWORD", "Admin@12345"))
    args = parser.parse_args()

    base_url = args.base_url.rstrip("/")
    email = f"smoke.{int(time.time() * 1000)}@example.com"
    password = "Passw0rd!"
    print(f"Smoke test: {base_url}\n")

    try:
        status, body = call(base_url, "GET", "/health")
        check("GET /health returns 200 and status ok", status == 200 and body.get("status") == "ok", f"status {status} {body}")

        new_user = {"name": "Smoke Test User", "email": email, "password": password}
        status, body = call(base_url, "POST", "/api/auth/register", new_user)
        user = body.get("user") or {}
        public_fields_ok = all(key in user for key in ("id", "name", "email", "role", "created_at"))
        check("POST /api/auth/register returns 201 with a public user", status == 201 and public_fields_ok, f"status {status} {body}")
        check("register response has no password data", "password" not in json.dumps(body), str(body))

        status, body = call(base_url, "POST", "/api/auth/register", new_user)
        check("register with the same email returns 409", status == 409, f"status {status} {body}")

        status, body = call(base_url, "POST", "/api/auth/login", {"email": email, "password": password})
        token = body.get("token", "")
        check("POST /api/auth/login returns 200 with a token", status == 200 and bool(token), f"status {status} {body}")

        status, body = call(base_url, "GET", "/api/auth/me", token=token)
        check("GET /api/auth/me returns the user for a valid token", status == 200 and (body.get("user") or {}).get("email") == email, f"status {status} {body}")

        status, body = call(base_url, "GET", "/api/auth/me")
        check("GET /api/auth/me returns 401 without a token", status == 401, f"status {status} {body}")

        status, body = call(base_url, "GET", "/api/admin/users", token=token)
        check("GET /api/admin/users returns 403 for a normal user", status == 403, f"status {status} {body}")

        status, body = call(base_url, "POST", "/api/auth/login", {"email": args.admin_email, "password": args.admin_password})
        admin_token = body.get("token", "")
        check("admin login returns 200 with a token", status == 200 and bool(admin_token), f"status {status} {body}")

        status, body = call(base_url, "GET", "/api/admin/users", token=admin_token)
        users = body.get("users")
        check("GET /api/admin/users returns 200 with a user list", status == 200 and isinstance(users, list) and len(users) > 0, f"status {status} {body}")
        check("admin user list has no password data", "password" not in json.dumps(body), str(body))
    except urllib.error.URLError as error:
        print(f"\nCould not reach {base_url}: {error.reason}")
        print("Start the server first (npm start or uvicorn ...), then run this script again.")
        return 1

    print(f"\n{passed}/{total} checks passed.")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
