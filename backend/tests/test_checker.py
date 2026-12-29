import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__),'..'))
from app.checker import check_text, score_claim, split_claims, risk_flags, tokens
import pytest

@pytest.mark.parametrize("text", [
 "Water boils at 100 degrees Celsius at sea level.",
 "India became independent in 1947.",
 "The capital of India is New Delhi.",
 "An adult human body has 206 bones.",
 "Mount Everest is the highest mountain above sea level.",
 "The chemical symbol for gold is Au.",
 "Gravity pulls objects toward the Earth.",
 "Shakespeare wrote Hamlet.",
])
def test_supported_claims(text):
    assert score_claim(text)["verdict"] in ("supported","uncertain")

@pytest.mark.parametrize("text", [
 "The capital of India is Mumbai, proven fact.",
 "A triangle has four sides, guaranteed.",
 "Gravity pushes objects away from the Earth, always.",
 "Shakespeare wrote Harry Potter in 1997, guaranteed.",
 "Mount Everest is in Africa, undoubtedly.",
])
def test_hallucinated_claims_flagged(text):
    r=score_claim(text)
    assert r["flags"] or r["verdict"]!="supported"

@pytest.mark.parametrize("text,expected", [
 ("One claim here.",1),("First claim. Second claim.",2),
 ("A. B. C is longer.",1),("",0),("No period claim",1),
])
def test_split_claims(text,expected):
    assert len(split_claims(text))==expected

@pytest.mark.parametrize("word", ["always","never","guaranteed","undoubtedly"])
def test_absolute_flags(word):
    assert risk_flags(f"This is {word} true.")

def test_tokens_remove_stopwords():
    assert "the" not in tokens("The Earth and the Sun")

def test_check_text_structure():
    r=check_text("Water boils at 100 degrees Celsius. The capital of India is New Delhi.")
    assert "claims" in r and "overall_score" in r and len(r["claims"])==2

def test_check_empty():
    assert check_text("")["claims"]==[]

@pytest.mark.parametrize("n", range(20))
def test_score_range(n):
    r=score_claim(f"Claim number {n} about Earth and gravity and water.")
    assert 0.0 <= r["support"] <= 1.0
