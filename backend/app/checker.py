"""Hallucination checker core logic.

Approach: split AI text into claims (sentences), score each claim against a
small trusted knowledge base using token overlap (TF-IDF style weighting),
and flag claims with low support, invented numbers, or absolute language.
No external API needed, so it runs anywhere and is fully testable.
"""
import math, re
from collections import Counter

STOP=set("the a an is are was were of to in on for and or with as by at from that this it its be has have had not but".split())

KNOWLEDGE=[
 "Water boils at 100 degrees Celsius at sea level.",
 "The Earth orbits the Sun once every 365 days.",
 "India became independent in 1947.",
 "The capital of India is New Delhi.",
 "Python is a programming language created by Guido van Rossum.",
 "The human body has 206 bones in an adult.",
 "Photosynthesis converts sunlight water and carbon dioxide into oxygen and glucose.",
 "The speed of light in vacuum is about 300000 kilometres per second.",
 "Mount Everest is the highest mountain above sea level.",
 "Shakespeare wrote Hamlet and Macbeth.",
 "The chemical symbol for gold is Au.",
 "DNA carries genetic instructions in living organisms.",
 "The Amazon is a river in South America.",
 "Gravity pulls objects toward the Earth.",
 "A triangle has three sides and angles summing to 180 degrees.",
]

def tokens(text):
    return [t for t in re.findall(r"[a-z0-9]+", text.lower()) if t not in STOP]

def idf_map(docs):
    n=len(docs); df=Counter()
    for d in docs:
        for t in set(tokens(d)): df[t]+=1
    return {t: math.log((n+1)/(c+1))+1 for t,c in df.items()}

IDF=idf_map(KNOWLEDGE)
KB_VECS=[]
for doc in KNOWLEDGE:
    c=Counter(tokens(doc)); KB_VECS.append({t:c[t]*IDF.get(t,1) for t in c})

def cosine(a,b):
    if not a or not b: return 0.0
    dot=sum(a[t]*b.get(t,0) for t in a)
    na=math.sqrt(sum(v*v for v in a.values())); nb=math.sqrt(sum(v*v for v in b.values()))
    return dot/(na*nb) if na and nb else 0.0

def split_claims(text):
    parts=re.split(r"(?<=[.!?])\s+", text.strip())
    return [p.strip() for p in parts if len(p.strip())>3]

ABSOLUTE=["always","never","guaranteed","100%","everyone knows","proven fact","undoubtedly"]
def risk_flags(claim):
    flags=[]; low=claim.lower()
    for word in ABSOLUTE:
        if word in low: flags.append("absolute language: "+word)
    if re.search(r"\b\d{4,}\b", claim): flags.append("large specific number")
    if "studies show" in low and "http" not in low: flags.append("unnamed study claim")
    return flags

def score_claim(claim):
    c=Counter(tokens(claim)); vec={t:c[t]*IDF.get(t,1.5) for t in c}
    scores=[cosine(vec,kb) for kb in KB_VECS]
    best=max(scores, default=0.0)
    best_doc=KNOWLEDGE[scores.index(best)] if scores else ""
    flags=risk_flags(claim)
    support=best
    # numbers in the claim that contradict the closest trusted fact
    claim_nums=set(re.findall(r"\d+", claim)); kb_nums=set(re.findall(r"\d+", best_doc))
    if claim_nums and kb_nums and not claim_nums.issubset(kb_nums):
        flags.append("number contradicts trusted fact")
        support=max(0.0, support-0.45)
    # capitalised names that appear in no trusted fact
    names=[w for w in re.findall(r"\b[A-Z][a-z]+\b", claim)[1:]]
    kb_text=" ".join(KNOWLEDGE)
    unknown=[n for n in names if n not in kb_text]
    if unknown:
        flags.append("unknown entity: "+", ".join(sorted(set(unknown))))
        support=max(0.0, support-0.25)
    if flags: support=max(0.0, support-0.12*len(flags))
    if support>=0.45: verdict="supported"
    elif support>=0.2: verdict="uncertain"
    else: verdict="likely hallucination"
    return {"claim":claim,"support":round(support,3),"verdict":verdict,"flags":flags}

def check_text(text):
    claims=[score_claim(c) for c in split_claims(text)]
    if not claims:
        return {"claims":[],"overall_score":0.0,"verdict":"no claims found"}
    overall=round(sum(c["support"] for c in claims)/len(claims),3)
    bad=sum(1 for c in claims if c["verdict"]=="likely hallucination")
    verdict="mostly supported" if bad==0 else ("mixed" if bad<len(claims) else "likely hallucinated")
    return {"claims":claims,"overall_score":overall,"verdict":verdict}
