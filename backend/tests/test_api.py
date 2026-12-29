import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__),'..'))
from fastapi.testclient import TestClient
from app.main import app
import pytest

client=TestClient(app)

def test_health():
    r=client.get("/health"); assert r.status_code==200 and r.json()["status"]=="ok"

def test_knowledge():
    r=client.get("/knowledge"); assert r.json()["count"]>=10

def test_register_and_login():
    r=client.post("/auth/register",json={"email":"a@test.in","password":"secret123"})
    assert r.status_code==200 and r.json()["token"]
    r2=client.post("/auth/login",json={"email":"a@test.in","password":"secret123"})
    assert r2.status_code==200

def test_wrong_password():
    client.post("/auth/register",json={"email":"b@test.in","password":"secret123"})
    r=client.post("/auth/login",json={"email":"b@test.in","password":"wrong"})
    assert r.status_code==401

def test_check_requires_login():
    assert client.post("/check",json={"text":"Water boils."}).status_code==401

def test_check_flow():
    token=client.post("/auth/register",json={"email":"c@test.in","password":"secret123"}).json()["token"]
    r=client.post("/check",json={"text":"The capital of India is New Delhi."},headers={"Authorization":"Bearer "+token})
    assert r.status_code==200 and r.json()["claims"]
    h=client.get("/history",headers={"Authorization":"Bearer "+token})
    assert len(h.json()["items"])==1

@pytest.mark.parametrize("i", range(15))
def test_register_many(i):
    r=client.post("/auth/register",json={"email":f"user{i}@test.in","password":"secret123"})
    assert r.status_code==200
