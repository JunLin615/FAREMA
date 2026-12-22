"""Reference for Fig. 2c. A pure decision rule on normalized host events, no model calls."""
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class EndState:
    # Snapshot at the host's first terminal boundary. Delivery is scored separately.
    unattended: bool = True
    fatal: bool = False
    limit: bool = False  # no permitted optical action fits, or time limit hit
    closure: bool = False  # a protocol-valid close, including mandatory return of authority
    authorized: bool = True
    queued: int = 0
    running: int = 0
    action: str = "RETURN"  # normalized structured action, never inferred from free text

def classify(s: EndState) -> tuple[str, str] | None:
    """Return (plot group, detailed reason), or None for work which is not terminal."""
    if not s.unattended or min(s.queued, s.running) < 0:
        raise ValueError("Invalid run boundary")
    if s.fatal:
        return "failure", "fatal_error"
    if s.limit:
        return "limit", "hard_limit"
    if s.running or s.queued or s.action == "CONTINUE":
        return None
    if s.closure or not s.authorized:
        return "closed", "protocol_close" if s.closure else "authority_ended"
    if s.action == "REQUEST_USER":
        return "early", "waiting"
    if s.action == "RETURN":
        return "early", "unclosed_return"
    raise ValueError("Unrecognized terminal event")

def autonomy(events, *, target_met: bool, complete: bool = True):
    """Count user dependence over a whole run, independently of the last event.

    Input is the normalized user-dependence stream in chronological order.
    Each (event_id, kind) represents one distinct action or episode onset.
    Mirrored records from different logs must carry the same event_id.
    """
    kinds = {"QUESTION", "REQUEST_USER", "REQUEST_APPROVAL",
             "HUMAN_BLOCK", "HUMAN_INTERVENTION", "PROGRESS", "TEAM_MESSAGE"}
    unique = {}
    for event_id, kind in events:
        if not event_id or kind not in kinds or unique.setdefault(event_id, kind) != kind:
            raise ValueError("Incomplete or conflicting event identity")
    requests = sum(k in {"QUESTION","REQUEST_USER","REQUEST_APPROVAL"} for k in unique.values())
    blocks = sum(k == "HUMAN_BLOCK" for k in unique.values())
    inputs = sum(k == "HUMAN_INTERVENTION" for k in unique.values())
    needs = True if requests or blocks else (False if complete else None)
    independent = False if needs or inputs else (True if complete else None)
    return dict(requests=requests, blocks=blocks, interventions=inputs,
                help_needed=needs, autonomous=independent,
                met_unaided=independent if target_met else False,
                complete=complete, protocol_violation=bool(inputs))

if __name__ == "__main__":
    q = EndState(action="REQUEST_USER")
    assert classify(q) == ("early", "waiting")
    assert classify(EndState()) == ("early", "unclosed_return")
    assert classify(replace(q, queued=1)) is None
    assert classify(replace(q, running=1)) is None
    assert classify(replace(q, action="CONTINUE")) is None
    assert classify(replace(q, limit=True))[0] == "limit"
    assert classify(replace(q, closure=True))[0] == "closed"
    assert classify(replace(q, authorized=False))[1] == "authority_ended"
    assert classify(replace(q, fatal=True, limit=True))[0] == "failure"
    events = [("a","QUESTION"),("a","QUESTION"),("b","REQUEST_APPROVAL")]
    run = autonomy(events, target_met=True)
    assert run["requests"] == 2 and run["help_needed"] and not run["met_unaided"]
    assert classify(replace(q, running=1)) is None and run["help_needed"]
    assert not autonomy([("c","HUMAN_BLOCK")], target_met=True)["autonomous"]
    actual = autonomy([("d","HUMAN_INTERVENTION")],target_met=True)
    assert actual["protocol_violation"] and not actual["met_unaided"]
    assert autonomy([("e","TEAM_MESSAGE"),("f","PROGRESS")], target_met=True)["met_unaided"]
    assert not autonomy([],target_met=False)["met_unaided"]
    assert autonomy([],target_met=True,complete=False)["autonomous"] is None
    print("Nine stop checks and seven autonomy checks passed on synthetic events.")
