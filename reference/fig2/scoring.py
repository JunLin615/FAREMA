"""Fig. 2 v0.2. Pure offline reference. No optical engine, sampling, or model calls."""
from dataclasses import dataclass
from itertools import product, groupby
from math import fsum, isfinite
from statistics import mean, median


@dataclass(frozen=True)
class Version:
    seq: int                  # successful atomic portfolio commit
    spent: int                # exact cumulative CPU units, same unit as budget
    keys: tuple[str, ...]     # entire active portfolio after commit


@dataclass(frozen=True)
class Reading:
    feasible: bool            # nominal base gate, not the reference delivery gate
    mtf: float | None = None
    ttl: float | None = None
    passed: int | None = None  # confirmed passes after compensation among 128
    family: str | None = None
    unknown: int = 0


def flags(passed, unknown, threshold):
    """Bounds and three-state decision, conditional on nominal reference success."""
    if (any(type(x) is not int for x in (passed, unknown, threshold)) or
            min(passed, unknown) < 0 or passed + unknown > 128 or not 2 <= threshold <= 128):
        raise ValueError("Need a frozen pass threshold and valid counts")
    robust = True if passed >= threshold else False if passed+unknown < threshold else None
    return (passed/128, (passed+unknown)/128), robust


def snapshots(versions, budget, stop_spent, cuts=(50,100)):
    """One verified complete ledger, from seed through the first terminal boundary."""
    if (type(budget) is not int or budget <= 0 or type(stop_spent) is not int
            or not 0 <= stop_spent <= budget or tuple(cuts) not in ((50,100),(25,50,75,100))):
        raise ValueError("Invalid budget or unscheduled cut")
    if not versions or versions[0].seq != 0 or versions[0].spent != 0 or len(versions[0].keys)!=1:
        raise ValueError("Need the single initial seed at zero")
    last, used = -1, 0
    for v in versions:
        if (type(v.seq) is not int or type(v.spent) is not int or v.seq <= last
                or not used <= v.spent <= stop_spent or not isinstance(v.keys, tuple)
                or len(v.keys) > 20 or len(set(v.keys)) != len(v.keys)
                or not all(isinstance(k,str) and k for k in v.keys)):
            raise ValueError("Invalid commit or portfolio")
        last, used = v.seq, v.spent
    out = {0: versions[0].keys}
    for cut in cuts:
        out[cut] = next(v.keys for v in reversed(versions) if v.spent*100 <= budget*cut)
    return out


def blind_keys(views):
    """Union for measurement scheduling ONLY. Deduplicate within a frozen test config."""
    return set().union(*views.values())


def volume(points):
    """Union of origin-anchored boxes, by exact coordinate slicing."""
    if not points:
        return 0.0
    if len(points[0]) == 1:
        return max(p[0] for p in points)
    edges = sorted({0.0, *(p[0] for p in points)})
    return fsum((x1 - x0) * volume([p[1:] for p in points if p[0] >= x1])
                for x0, x1 in zip(edges, edges[1:]))


def score(task, views, readings, *, margin=0.1, y_ref=0., nominal_2d=False):
    """Whole-run score for complete adjudicated readings. Only specified views are used."""
    if set(views) not in ({0,50,100},{0,25,50,75,100}) or len(views[0]) != 1:
        raise ValueError("Missing or unscheduled snapshot")
    if any(len(keys)>20 or len(set(keys))!=len(keys) for keys in views.values()):
        raise ValueError("Invalid snapshot size or duplicate")
    m0, l0 = task["base_min_mtf"], task["base_max_ttl_mm"]
    mt, lt = task["target_min_mtf"], task["target_max_ttl_mm"]
    floor, k = task["effective_min_ttl_mm"], task["min_passes_128"]
    flags(0,0,k)
    a,n = task["half_stroke_um"],task["focus_steps_per_side"]
    if a is None or not isfinite(a) or a <= 0 or type(n) is not int or n <= 0:
        raise ValueError("Freeze the shared focus grid before scoring")
    if (floor is None or not 0 < floor < lt <= l0 or not 0 < m0 <= mt <= 1 or
            not 0 <= margin < 1 or not -1 < y_ref < 1):
        raise ValueError("Freeze the task's physical scales before scoring")
    if not blind_keys(views) <= readings.keys():
        raise ValueError("Missing measurement, not a failed design")

    vectors, aux, sat = {}, {}, set()
    for h in sorted(blind_keys(views)):
        p = readings[h]
        if type(p.feasible) is not bool:
            raise ValueError("Unknown nominal gate")
        if not p.feasible:
            continue
        if (not p.family or p.mtf is None or p.ttl is None
                or not m0 <= p.mtf <= 1 or not 0 < p.ttl <= l0):
            raise ValueError("Incomplete nominal reading")
        (y,_), _ = flags(p.passed,p.unknown,k)
        if p.unknown:
            raise ValueError("Use bounds for unresolved trials, not a point HV")
        if p.ttl <= floor:
            sat.add(h)
        def xy(a):
            m = (1-a)*m0
            ell = (1+a)*l0
            return ((p.mtf-m)/(1-m), min(1.,max(0.,(ell-p.ttl)/(ell-floor))))
        vectors[h] = xy(margin) + (() if nominal_2d else (max(0.,y-y_ref),))
        z = xy(.1) + (y,)   # auxiliary scores always use the primary physical scale
        aux[h] = {"U_mean":mean(z),"U_min":min(z)}

    if views[0][0] not in vectors:
        raise ValueError("Unqualified seed")
    def hv(keys):
        return volume([vectors[h] for h in sorted(keys) if h in vectors])

    def evaluate(keys):
        valid = set(keys) & vectors.keys()
        refs = {h for h in valid if readings[h].mtf >= mt and readings[h].ttl <= lt}
        robust = {h for h in refs if readings[h].passed >= k}
        out = dict(H=hv(valid), K=len({readings[h].family for h in valid}),
                   S_nom=bool(refs), S_rob=bool(robust), S=bool(robust),
                   Y=max((readings[h].passed/128 for h in robust),default=None),
                   saturated=len(valid & sat), n_valid=len(valid))
        for label in ("U_mean","U_min"):
            best = max((aux[h][label] for h in valid),default=None)
            out[label] = best
            out[label+"_keys"] = sorted(h for h in valid if aux[h][label]==best)
        return out

    at = {c:evaluate(views[c]) for c in sorted(views)}
    if at[0]["S_nom"]:
        raise ValueError("The seed must not meet nominal reference delivery")
    curve = {c:row["H"]-at[0]["H"] for c,row in at.items()}
    mid, end = at[50], at[100]
    both = hv(set(views[50]) | set(views[100]))
    return dict(**end, G=curve[100], late=end["H"]-mid["H"], curve=curve, by_cut=at,
                new=both-mid["H"], lost=both-end["H"], mid_rob=mid["S_rob"],
                regret=mid["S_rob"] and not end["S_rob"],
                observed_then_lost=any(x["S_rob"] for x in at.values()) and not end["S_rob"])


def continuation(outcomes, cap=3):
    """Separate extension. Boolean S_rob at zero and after each delivered prompt.
    Input traces end only at a verified end/limit or the cap. No replies are sent.
    """
    if not outcomes or type(cap) is not int or cap < 0:
        raise ValueError("Need a complete follow-up cohort and prompt cap")
    if any(not 1 <= len(row) <= cap+1 or any(type(x) is not bool for x in row)
           for row in outcomes):
        raise ValueError("Unresolved or invalid follow-up")
    first = [next((i for i,ok in enumerate(row) if ok),None) for row in outcomes]
    return dict(first=first, actual=[len(row)-1 for row in outcomes],
                retained=[mean(r[min(h,len(r)-1)] for r in outcomes) for h in range(cap+1)],
                ever=[mean(t is not None and t<=h for t in first) for h in range(cap+1)])


def summarize(vals):
    """Run-level accounting. Conditional results carry their denominators."""
    n = len(vals)
    if not n:
        raise ValueError("Missing assignments")
    m = sum(v["mid_rob"] for v in vals)
    lost = sum(v["regret"] for v in vals)
    out = dict(n=n, K=median(v["K"] for v in vals), regret_n=lost, mid_rob_n=m,
               regret_if_mid=lost/m if m else None, regret_all=lost/n)
    for field in ("G","late","new","lost","S_nom","S_rob","Y","U_mean","U_min"):
        known = [v[field] for v in vals if v[field] is not None]
        out[field] = mean(known) if known else None
        out[field+"_n"] = len(known)
    return out


def paired(matrix, results):
    """One row per scheduled ID, complete balanced assignments only. No implicit dropping of missing runs."""
    if len(matrix) != 180 or {r["run_id"] for r in matrix} != set(results) or len(results) != 180:
        raise ValueError("Require all assignments with known outcomes")
    for r in matrix:
        if sorted(results[r["run_id"]]["curve"]) != [0] + list(map(int,r["blind_cuts_pct"].split("|"))):
            raise ValueError("Snapshot schedule differs from assignment")
    index = {(r["task"], r["model_label"], int(r["repeat"]), r["arm"]): results[r["run_id"]]
             for r in matrix}
    tasks, models = (sorted({k[i] for k in index}) for i in [0,1])
    if len(tasks) != 3 or len(models) != 4 or len(index) != 180:
        raise ValueError("Check design balance")
    blocks = list(product(tasks,models,range(1,6)))
    means, contrasts, K, arms = {}, {}, {}, {}
    for arm in ("B0","B1","Full"):
        vals = [index[b+(arm,)] for b in blocks]
        arms[arm] = summarize(vals)
        dense = [v for v in vals if 25 in v["curve"]]
        if len(dense) != 12:
            raise ValueError("Wrong quarter-cut cohort")
        arms[arm]["curve_all"] = {c:mean(v["curve"][c] for v in vals) for c in (0,50,100)}
        arms[arm]["curve_subset"] = {c:mean(v["curve"][c] for v in dense) for c in (0,25,50,75,100)}
        means[arm] = mean(v["G"] for v in vals)
        K[arm] = median(v["K"] for v in vals)
    for arm in ("B0","B1"):
        diffs = [(b, index[b+("Full",)]["G"]-index[b+(arm,)]["G"]) for b in blocks]
        cells = {}
        for cell, group in groupby(diffs, key=lambda pair: pair[0][:2]):
            points = [d for _,d in group]
            cells[cell] = dict(points=points, mean=mean(points), spread=(min(points),max(points)))
        absolute = mean(c["mean"] for c in cells.values())
        pct = 100*absolute/means[arm] if means[arm] > 0 else None
        shared = [(index[b+("Full",)]["Y"],index[b+(arm,)]["Y"]) for b in blocks]
        dy = [x-y for x,y in shared if x is not None and y is not None]
        contrasts[arm] = dict(cells=cells, difference=absolute, percent=pct,
                              Y_shared_n=len(dy), Y_shared_diff=mean(dy) if dy else None)
    return dict(arms=arms,G=means,K=K,Full_minus=contrasts)
