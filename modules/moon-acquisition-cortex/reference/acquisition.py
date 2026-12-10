# SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon)
# SPDX-License-Identifier: Apache-2.0
"""Pure acquisition-contract checks; no network or external side effects."""
from decimal import Decimal
import re
MONEY = re.compile(r"^[0-9]+(?:\.[0-9]{1,2})?$")
PHONE = re.compile(r"^\+[1-9][0-9]{6,14}$")
DOMESTIC = re.compile(r"^[0-9]{5,15}$")
LEVELS = {"category":0,"chain_catalogue":1,"branch_listing":2,"seller_confirmation":3,"reservation":4,"purchase":5}
TRANSITIONS = {
    "desired":{"selected","discarded"},
    "selected":{"contacted","quoted","reserved","acquired","discarded"},
    "contacted":{"quoted","reserved","acquired","discarded","selected"},
    "quoted":{"reserved","acquired","discarded","selected"},
    "reserved":{"acquired","discarded","selected"},
    "acquired":set(), "discarded":{"desired"}
}
def total_cost(components):
    """Caller enumerates every required component; None means unknown."""
    if not isinstance(components,dict) or not components:
        raise ValueError("nonempty component mapping required")
    subtotal=Decimal("0")
    unknown=[]
    for key,value in components.items():
        if not isinstance(key,str) or not key.strip():
            raise ValueError("named component required")
        if value is None:
            unknown.append(key)
        elif not isinstance(value,str) or not MONEY.fullmatch(value):
            raise ValueError("nonnegative decimal string required")
        else:
            subtotal+=Decimal(value)
    amount=format(subtotal,".2f")
    return {"known_subtotal":amount,"unknown":unknown,"total":None if unknown else amount}
def hard_status(requirements):
    statuses=list(requirements)
    if any(s not in {"pass","fail","unknown"} for s in statuses):
        raise ValueError("invalid requirement state")
    return "excluded" if "fail" in statuses else "unresolved" if "unknown" in statuses else "pass"
def budget_status(cost,cap):
    ceiling=Decimal(total_cost({"cap":cap})["total"])
    if Decimal(cost["known_subtotal"])>ceiling:
        return "excluded"
    return "unresolved" if cost["total"] is None else "pass"
def stock_claim(kind,current,branch_match):
    if kind not in LEVELS or type(current) is not bool or type(branch_match) is not bool:
        raise ValueError("invalid evidence")
    if not current: return "stale"
    if not branch_match or LEVELS[kind]<3: return "lead"
    if kind=="purchase": return "historical_purchase"
    if kind=="reservation": return "reservation_reported"
    return "seller_confirmation"
def contact_node(selected_ids,contacts,domestic=False):
    """Caller verifies public business association; no country inference."""
    by_id={}
    for c in contacts:
        if c["id"] in by_id: raise ValueError("ambiguous duplicate supplier id")
        by_id[c["id"]]=c
    lines,omitted,seen=[],[],set()
    for key in selected_ids:
        c=by_id.get(key)
        if not c or c.get("verified") is not True:
            omitted.append((key,"unverified")); continue
        n=c.get("international")
        if not isinstance(n,str) or not PHONE.fullmatch(n):
            omitted.append((key,"invalid international format")); continue
        out=c.get("domestic") if domestic else n
        if domestic and (not isinstance(out,str) or not DOMESTIC.fullmatch(out)):
            omitted.append((key,"missing verified domestic format")); continue
        if n in seen:
            omitted.append((key,"duplicate number")); continue
        seen.add(n); lines.append(out)
    return {"text":"\n".join(lines),"omitted":omitted}
def compare_plans(plans,cap=None):
    """Only supplied plans with confirmed coverage, hard fit and complete cost qualify."""
    eligible,unresolved,excluded=[],[],[]
    for p in plans:
        status=hard_status(p["hard"]); cost=total_cost(p["components"])
        if status=="excluded" or (cap is not None and budget_status(cost,cap)=="excluded"):
            excluded.append(p["id"])
        elif status=="unresolved" or p.get("coverage")!="confirmed" or cost["total"] is None:
            unresolved.append(p["id"])
        else: eligible.append((p["id"],Decimal(cost["total"])))
    minimum=min((c for _,c in eligible),default=None)
    return {"lowest_confirmed":[i for i,c in eligible if c==minimum],
            "total":None if minimum is None else format(minimum,".2f"),
            "unresolved":unresolved,"excluded":excluded}
def validate_events(events):
    """Validate progression and evidence presence, not evidence authenticity."""
    prior=None
    for e in events:
        state=e.get("state"); evidence=e.get("evidence")
        if state not in TRANSITIONS or not isinstance(evidence,str) or not evidence.strip():
            raise ValueError("known state and evidence required")
        if prior is None and state!="desired": raise ValueError("first state must be desired")
        if prior is not None and state not in TRANSITIONS[prior]: raise ValueError("invalid transition")
        if state=="quoted" and (e.get("price_kind")!="quoted" or e.get("amount") is None):
            raise ValueError("quote needs amount and quoted class")
        if state=="acquired" and e.get("price_kind") not in {None,"paid"}:
            raise ValueError("acquisition price must be paid")
        if e.get("amount") is not None: total_cost({"amount":e["amount"]})
        prior=state
    if prior is None: raise ValueError("empty history")
    return prior
