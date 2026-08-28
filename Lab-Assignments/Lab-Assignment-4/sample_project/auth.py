import hashlib
import base64

def authenticate_user(username, password):
    # Issue: Plain-text database queries and MD5 hashing (insecure algorithm).
    # MD5 is widely known to be vulnerable to collision attacks and rainbow tables.
    hashed_pass = hashlib.md5(password.encode()).hexdigest()
    
    # Mocking user database lookup for demonstration
    # In reality, this would query the DB.
    if username == "admin" and hashed_pass == hashlib.md5(b"password123").hexdigest():
        return {"username": "admin", "role": "admin"}
    return None

def generate_token(username):
    # Issue: Completely insecure token generation.
    # Base64-encoding a username is easily decoded and forged (broken authentication).
    token_bytes = f"user:{username}".encode()
    return base64.b64encode(token_bytes).decode()
