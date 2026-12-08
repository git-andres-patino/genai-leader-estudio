# -*- coding: utf-8 -*-
import json, os, sys

VALID_SECTIONS = {"S1", "S2", "S3", "S4"}
VALID_SUBTOPICS = {
    "1.1", "1.2", "1.3", "1.4",
    "2.1", "2.2", "2.3", "2.4", "2.5",
    "3.1", "3.2", "3.3",
    "4.1", "4.2", "4.3",
}
SUBTOPIC_TO_SECTION = {s: f"S{s.split('.')[0]}" for s in VALID_SUBTOPICS}

def main():
    path = os.path.join(os.path.dirname(__file__), "..", "data", "questions.json")
    assert os.path.exists(path), f"Missing {path}"
    with open(path, encoding="utf-8") as f:
        qs = json.load(f)
    assert len(qs) == 172, f"Expected 172 questions, got {len(qs)}"
    seen_ids = set()
    covered_subtopics = set()
    pair_count = 0
    for q in qs:
        qid = q["id"]
        assert qid not in seen_ids, f"Duplicate id {qid}"
        seen_ids.add(qid)
        assert q["subtopicId"] in VALID_SUBTOPICS, f"Invalid subtopic {q.get('subtopicId')} on {qid}"
        assert q["sectionId"] == SUBTOPIC_TO_SECTION[q["subtopicId"]], f"Section mismatch on {qid}"
        covered_subtopics.add(q["subtopicId"])
        assert len(q.get("q", "").strip()) > 15, f"Empty question on {qid}"
        assert len(q.get("triggerClue", "").strip()) > 8, f"Missing triggerClue on {qid}"
        assert len(q.get("mentalRule", "").strip()) > 12, f"Missing mentalRule on {qid}"
        assert len(q.get("exp", "").strip()) > 15, f"Missing exp on {qid}"
        opts = q.get("options", [])
        assert len(opts) >= 2, f"Too few options on {qid}"
        assert sum(1 for o in opts if o[2] is True) >= 1, f"No correct option on {qid}"
        if q.get("confusionPairId"):
            pair_count += 1
    assert covered_subtopics == VALID_SUBTOPICS, f"Uncovered subtopics: {VALID_SUBTOPICS - covered_subtopics}"
    assert pair_count >= 50, f"Expected >=50 confusion-pair tagged questions for Contrastive Interleaving, got {pair_count}"
    print(f"PASS: 172/172 questions validated across all 15 official subtopics ({pair_count} in confusion pairs).")

if __name__ == "__main__":
    main()
