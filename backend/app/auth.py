"""JWT auth with hashed passwords (PBKDF2 from stdlib)."""
import hashlib, os, time
import jwt

SECRET=os.environ.get("TRUTHLENS_SECRET","dev-secret-change-in-production")
USERS={}

def hash_password(password, salt=None):
    salt=salt or os.urandom(16).hex()
    digest=hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), 100_000).hex()
    return salt, digest

def register(email, password):
    if email in USERS: return None
    salt,digest=hash_password(password)
    USERS[email]={"salt":salt,"digest":digest}
    return make_token(email)

def login(email, password):
    user=USERS.get(email)
    if not user: return None
    _,digest=hash_password(password, user["salt"])
    if digest!=user["digest"]: return None
    return make_token(email)

def make_token(email):
    return jwt.encode({"sub":email,"exp":int(time.time())+86400}, SECRET, algorithm="HS256")

def verify_token(token):
    try:
        return jwt.decode(token, SECRET, algorithms=["HS256"])["sub"]
    except Exception:
        return None
