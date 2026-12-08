# -*- coding: utf-8 -*-
"""Apply audit_result_N.json fixes to data/questions.json safely.
Refuses any fix that changes WHICH option letters are marked correct (answer-key safety)."""
import json, os, sys
base = os.path.join(os.path.dirname(__file__), "..")
qpath = os.path.join(base, "data", "questions.json")
qs = json.load(open(qpath, encoding="utf-8"))
byid = {q["id"]: q for q in qs}
applied, refused = [], []
for n in sys.argv[1:]:
    res = json.load(open(os.path.join(base, "tests", f"audit_result_{n}.json"), encoding="utf-8"))
    for it in res["issues_found"]:
        q = byid[it["id"]]; fix = it["proposed_fix"]
        if "options" in fix:
            old = [(o[0], o[2]) for o in q["options"]]
            new = [(o[0], o[2]) for o in fix["options"]]
            if old != new:
                refused.append((it["id"], "answer-key pattern would change", old, new)); continue
        if "subtopicId" in fix and "sectionId" not in fix:
            fix["sectionId"] = "S" + fix["subtopicId"].split(".")[0]
        q.update(fix); applied.append(it["id"])
json.dump(qs, open(qpath, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("APPLIED", len(applied), applied)
print("REFUSED", len(refused))
for r in refused: print(r)
