# Mock Web Application Project

This is a small mock application used for demonstrating the **Multi-Agent Software Project Assistant**.

## Project Modules
- `app.py`: Simple Flask API routing.
- `database.py`: Direct SQLite database helper.
- `auth.py`: Simple user authentication logic.
- `utils.py`: Sorting and math utilities.

## Intentional Flaws
This project has intentional security, scalability, and code quality issues:
- **Security**: Raw SQL string concatenation in `database.py`, MD5 password hashing, and insecure Base64 authentication token generation in `auth.py`.
- **Scalability**: Thread-unsafe database connections, inefficient sorting algorithms in `utils.py`.
- **Technical Debt**: Magic numbers, lack of separation of concerns, and duplicated database connection logic across routes.
