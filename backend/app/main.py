from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .checker import check_text, KNOWLEDGE
from . import auth

app=FastAPI(title="TruthLens API")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
HISTORY={}

class AuthIn(BaseModel):
    email: str
    password: str

class CheckIn(BaseModel):
    text: str

def current_user(authorization):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401, "login required")
    email=auth.verify_token(authorization[7:])
    if not email: raise HTTPException(401, "invalid token")
    return email

@app.get("/health")
def health(): return {"status":"ok","service":"truthlens"}

@app.post("/auth/register")
def register(body: AuthIn):
    token=auth.register(body.email, body.password)
    if not token: raise HTTPException(409, "email already registered")
    return {"token":token}

@app.post("/auth/login")
def login(body: AuthIn):
    token=auth.login(body.email, body.password)
    if not token: raise HTTPException(401, "wrong email or password")
    return {"token":token}

@app.post("/check")
def check(body: CheckIn, authorization: str = Header(None)):
    email=current_user(authorization)
    result=check_text(body.text)
    HISTORY.setdefault(email,[]).append({"text":body.text[:200],"score":result["overall_score"],"verdict":result["verdict"]})
    return result

@app.get("/history")
def history(authorization: str = Header(None)):
    email=current_user(authorization)
    return {"items":HISTORY.get(email,[])}

@app.get("/knowledge")
def knowledge(): return {"facts":KNOWLEDGE,"count":len(KNOWLEDGE)}
