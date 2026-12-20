"""Strict numeric-answer scorer. No eval, no model calls, no third-party dependencies.
Usage: python score_numeric.py fixtures.json responses.json
Each response: {"id":"...", "value": 123.0, "unit":"..."}.
This scores only specified numeric answers, not prose, reasoning or overall intelligence.
"""
from decimal import Decimal
from fractions import Fraction
import argparse, json, math
from pathlib import Path

def unique_pairs(pairs):
    d = {}
    for k, v in pairs:
        if k in d:
            raise ValueError("duplicate JSON key: " + k)
        d[k] = v
    return d

def bad_constant(s):
    raise ValueError("non-finite JSON literal: " + s)

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique_pairs, parse_float=Decimal, parse_constant=bad_constant)

def is_number(v):
    if isinstance(v, Decimal):
        return v.is_finite() and abs(v.as_tuple().exponent)<=1000 and len(v.as_tuple().digits)<=1000
    if type(v) not in (int,float):
        return False
    try:
        return math.isfinite(v)
    except OverflowError:
        return False

def score_one(f, r):
    if not isinstance(r, dict) or set(r) != {"id", "value", "unit"}:
        return False
    if r["id"] != f["id"] or r["unit"] != f["unit"] or not is_number(r["value"]):
        return False
    return abs(Fraction(str(r["value"])) - Fraction(str(f["value"]))) <= Fraction(str(f["abs_tol"]))

def score(fixtures, responses):
    if not isinstance(responses,list):
        raise ValueError("responses must be a JSON list")
    expected = {f["id"]: f for f in fixtures}
    if len(expected)!=len(fixtures):
        raise ValueError("duplicate fixture ID")
    seen = {}
    for r in responses:
        if not isinstance(r,dict) or type(r.get("id")) is not str:
            raise ValueError("invalid response")
        key=r["id"]
        if key not in expected or key in seen:
            raise ValueError("unknown or duplicate response ID")
        seen[key]=r
    return [{"id": key, "status": "NOT RUN" if key not in seen else ("PASS" if score_one(f, seen[key]) else "FAILED")} for key,f in expected.items()]

if __name__ == "__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("fixtures");ap.add_argument("responses")
    a=ap.parse_args()
    print(json.dumps(score(load(a.fixtures),load(a.responses)), indent=2))
