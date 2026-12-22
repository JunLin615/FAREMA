"""Offline unit tests. Test numbers are abstract fixtures, never task parameters."""
from math import isclose
import unittest

from itertools import product
from focus import focus_diagnostics
from stop_rule import EndState, autonomy, classify
from scoring import (Reading, Version, blind_keys, continuation, flags, paired, score,
                     snapshots, summarize, volume)

TASK = dict(base_min_mtf=.1, base_max_ttl_mm=10, target_min_mtf=.5,
            target_max_ttl_mm=6, effective_min_ttl_mm=3, min_passes_128=48,
            half_stroke_um=1, focus_steps_per_side=1)
SEED = Version(0,0,("s",))
READINGS = dict(s=Reading(True,.3,8,20,"a"), good=Reading(True,.6,5,56,"b"),
                fragile=Reading(True,.62,5,0,"c"), short=Reading(True,.4,3,80,"d"),
                bad=Reading(False))
CUTS = (25,50,75,100)


class Protocol(unittest.TestCase):
    def test_current_only(self):
        ledger = [SEED,Version(1,20,("history",)),Version(2,50,("good",)),
                  Version(3,51,("fragile",))]
        views = snapshots(ledger,100,60)
        self.assertEqual(blind_keys(views),{"s","good","fragile"})
        r = score(TASK,views,READINGS)
        self.assertTrue(r["regret"] and r["S_nom"] and not r["S_rob"])
        self.assertIsNone(r["Y"])
        self.assertEqual(r["K"],1)
        self.assertLess(r["G"],0)
        self.assertLess(r["late"],0)
        self.assertEqual(r["U_min"],0)
        self.assertEqual(r["U_mean_keys"],["fragile"])
        self.assertEqual(summarize([r])["regret_if_mid"],1)

    def test_capacity_is_not_a_stop(self):
        keys = tuple(map(str,range(20)))
        v = snapshots([SEED,Version(1,12,keys),Version(2,80,keys[1:]+("good",))],100,99)
        self.assertIn("good",v[100])
        with self.assertRaises(ValueError):
            snapshots([SEED,Version(1,12,keys+("other",))],100,99)

    def test_early_stop_tie_and_recovery(self):
        v = snapshots([SEED,Version(1,25,("bad",)),Version(2,25,("good",)),
                       Version(3,30,()),Version(4,42,("good",))],100,42,CUTS)
        self.assertTrue(all(v[c]==("good",) for c in CUTS))
        r=score(TASK,v,READINGS)
        self.assertEqual(r["late"],0)
        self.assertTrue(r["S"] and r["S_nom"] and r["Y"]==56/128)
        self.assertFalse(r["regret"])

    def test_two_cohorts_and_empty(self):
        v=snapshots([SEED,Version(1,25,("good",)),Version(2,40,())],100,45,CUTS)
        r=score(TASK,v,READINGS)
        self.assertTrue(r["observed_then_lost"] and not r["regret"])
        self.assertIsNone(summarize([r])["regret_if_mid"])
        self.assertEqual(r["K"],0)
        self.assertIsNone(r["U_min"])
        self.assertLess(r["G"],0)

    def test_simultaneous_gain_and_loss(self):
        v=snapshots([SEED,Version(1,50,("good",)),Version(2,90,("short",))],100,95)
        r=score(TASK,v,READINGS)
        self.assertGreater(min(r["new"],r["lost"]),0)
        self.assertAlmostEqual(r["new"]-r["lost"],r["late"])
        self.assertEqual(r["saturated"],1)
        for opts in ({"margin":0},{"margin":.2},{"y_ref":.05},{"y_ref":-.05},{"nominal_2d":True}):
            self.assertEqual(score(TASK,v,READINGS,**opts)["U_mean"],r["U_mean"])

    def test_threshold_and_unknown(self):
        self.assertIs(flags(48,0,48)[1],True)
        self.assertIs(flags(47,0,48)[1],False)
        self.assertIsNone(flags(47,1,48)[1])
        v=snapshots([SEED],100,0)
        with self.assertRaises(ValueError):
            score(TASK,v,{})
        with self.assertRaises(ValueError):
            score(TASK,v,{"s":Reading(True,.3,8,20,"a",1)})
        for field in ("effective_min_ttl_mm","min_passes_128","half_stroke_um","focus_steps_per_side"):
            with self.assertRaises(ValueError):
                score({**TASK,field:None},v,READINGS)

    def test_scale_and_auxiliary_ties(self):
        self.assertTrue(isclose(volume([(1,.5,.5),(.5,1,.5)]),.375))
        v=snapshots([SEED,Version(1,40,("good","twin"))],100,90)
        r=score(TASK,v,dict(READINGS,twin=READINGS["good"]))
        self.assertEqual(r["U_min_keys"],["good","twin"])
        self.assertEqual(r["K"],1)

    def test_prompt_outcomes(self):
        x=continuation([[True,False],[False,True],[False]],cap=2)
        self.assertEqual(x["first"],[0,1,None])
        self.assertEqual(x["retained"],[1/3]*3)
        self.assertEqual(x["ever"],[1/3,2/3,2/3])

    def test_focus_grid_and_inclusive_bounds(self):
        x=focus_diagnostics([(10,2),("9.999","2.001"),(None,2)],base_max_ttl_mm=10,
                            detector_gap_mm=2,half_stroke_um=1,focus_steps_per_side=1)
        self.assertEqual((x["planned"],x["known"],x["unknown"]),(9,6,3))
        self.assertEqual((x["ttl_excluded_fraction"],x["gap_excluded_fraction"]),(1/6,1/6))
        self.assertEqual(x["coverage"],2/3)

    def test_focus_overlap_and_missing(self):
        cfg=dict(base_max_ttl_mm=10,detector_gap_mm=2,half_stroke_um=1,focus_steps_per_side=1)
        x=focus_diagnostics([(11,1)],**cfg)
        self.assertEqual((x["ttl_excluded"],x["gap_excluded"]),(3,3))
        y=focus_diagnostics([(11,None)],**cfg)
        self.assertIsNone(y["ttl_excluded_fraction"])
        self.assertIsNone(y["gap_excluded_fraction"])
        self.assertEqual(y["coverage"],0)

    def test_end_to_end_contract(self):
        # All lens labels and readings below are artificial.
        full=tuple("x"+str(k) for k in range(19))+("good",)
        ledger=[SEED,Version(1,30,full),Version(2,55,full[:-1]+("fragile",)),
                Version(3,65,("fragile",))]
        views=snapshots(ledger,100,70)
        readings=dict(READINGS,**{h:Reading(False) for h in full[:-1]})
        r=score(TASK,views,readings)
        self.assertTrue(r["regret"] and r["S_nom"] and not r["S_rob"])
        self.assertIsNone(classify(EndState(action="REQUEST_USER",running=1)))
        self.assertEqual(classify(EndState(closure=True))[0],"closed")
        a=autonomy([("req","QUESTION"),("req","QUESTION")],target_met=r["S_rob"])
        self.assertEqual((a["requests"],a["interventions"],a["met_unaided"]),(1,0,False))

    def test_complete_aggregate(self):
        # Synthetic groups. No experimental assignment IDs, order or seeds.
        rows = []
        for task, model, rep, arm in product("abc", "1234", range(1,6), ("Full","B1","B0")):
            rows.append(dict(run_id=str(len(rows)), task=task, model_label=model, repeat=rep,
                             arm=arm, blind_cuts_pct="25|50|75|100" if rep==1 else "50|100"))
        total=sum(len(r["blind_cuts_pct"].split("|")) for r in rows)*20+3
        self.assertEqual(total*128,1106304)
        fixtures={}
        for row in rows:
            cuts=tuple(map(int,row["blind_cuts_pct"].split("|")))
            v=snapshots([SEED],100,0,cuts)
            fixtures[row["run_id"]]=score(TASK,v,READINGS)
        stats=paired(rows,fixtures)
        self.assertIsNone(stats["Full_minus"]["B1"]["percent"])
        self.assertEqual(stats["arms"]["Full"]["curve_subset"],dict.fromkeys((0,*CUTS),0))
        self.assertEqual(stats["arms"]["Full"]["curve_all"],dict.fromkeys((0,50,100),0))
        self.assertEqual(stats["Full_minus"]["B0"]["Y_shared_n"],0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
