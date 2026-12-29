import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__),'..'))
from app import auth
import pytest

def test_hash_differs():
    s1,d1=auth.hash_password("secret123"); s2,d2=auth.hash_password("secret123")
    assert d1!=d2

@pytest.mark.parametrize("i", range(10))
def test_token_roundtrip(i):
    token=auth.make_token(f"u{i}@test.in")
    assert auth.verify_token(token)==f"u{i}@test.in"

def test_bad_token():
    assert auth.verify_token("not-a-token") is None
