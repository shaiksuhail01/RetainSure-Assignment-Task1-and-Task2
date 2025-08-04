## Major Issues Identified

1. **SQL Injection Vulnerabilities**  
   - All SQL queries used string formatting.  
   - 🛠 Fixed by switching to parameterized queries.

2. **Plain Text Passwords**  
   - Passwords were stored and matched in plain text.  
   - 🛠 Used `bcrypt` to hash passwords during creation and verify during login.

3. **Poor Code Structure**  
   - All logic was in `app.py`.  
   - 🛠 Refactored into modular structure: `routes.py`, `utils.py`, `db.py`.

4. **No Error Handling or Status Codes**  
   - Errors returned as plain strings.  
   - 🛠 Used proper `try-except`, `jsonify`, and appropriate HTTP status codes.

5. **No Testing**  
   - 🛠 Added tests for critical endpoints using `pytest`.

## Changes Made

- Created modular structure with a proper Flask Blueprint.
- Separated DB access logic and utility functions.
- Implemented secure password handling.
- Improved JSON-based responses.
- Added automated tests for main API functionality.

## Assumptions

- Used in-memory SQLite (`check_same_thread=False`) for simplicity.
- Assumed initial DB is created using `init_db.py` and reused for tests.

## What I'd Do with More Time

- Add input validation using `pydantic` or `marshmallow`.
- Replace SQLite with PostgreSQL and use SQLAlchemy.
- Implement request logging and authentication tokens (JWT).
- Improve test coverage, mocking, and CI setup.

## AI Usage

- Used ChatGPT as a code assistant for structuring, security guidance, and test writing.
