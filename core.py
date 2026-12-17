"""Pure, offline audit logic. No external service calls."""
from datetime import datetime, timezone
import math

def integer(v, low=0, high=10**12):
    if type(v) is not int or not low<=v<=high: raise ValueError("invalid integer")
    return v

def number(v, low, high):
    if type(v) not in (int,float) or not low<=v<=high or not math.isfinite(v): raise ValueError("invalid number")
    return v

def sequence(v, limit=10000):
    if not isinstance(v,list) or len(v)>limit: raise ValueError("invalid list")
    return v

def label(v):
    if not isinstance(v,str) or not v.strip() or len(v)>256: raise ValueError("invalid identifier")
    return v

def digest(v):
    if not isinstance(v,str) or len(v)!=64 or any(c not in "0123456789abcdef" for c in v): raise ValueError("invalid SHA256")
    return v

def instant(v):
    if not isinstance(v,str): raise ValueError("invalid timestamp")
    t=datetime.fromisoformat(v.replace("Z","+00:00"))
    if t.tzinfo is None: raise ValueError("timezone required")
    return t.astimezone(timezone.utc)

def audit(d):
    scope=label(d["scope"]); now=instant(d["as_of"])
    assets=sequence(d["assets"]); seen=set(); issues=[]
    if not assets: raise ValueError("empty asset inventory")
    for a in assets:
        ident=label(a["id"]); digest(a["sha256"])
        if ident in seen: raise ValueError("duplicate asset")
        seen.add(ident); reasons=[]
        if not isinstance(a.get("evidence_id"),str) or not a["evidence_id"].strip(): reasons.append("missing_evidence")
        if scope not in sequence(a.get("scopes",[])): reasons.append("scope_not_granted")
        if a.get("expires_at") is not None and instant(a["expires_at"])<=now: reasons.append("expired")
        if type(a.get("attribution_required")) is not bool: reasons.append("attribution_policy_unknown")
        elif a["attribution_required"] and (not isinstance(a.get("attribution"),str) or not a["attribution"].strip()): reasons.append("missing_attribution")
        if reasons: issues.append({"id":ident,"reasons":reasons})
    return {"allowed":not issues,"issues":issues}
