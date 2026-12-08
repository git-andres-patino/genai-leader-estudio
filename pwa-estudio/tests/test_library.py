# -*- coding: utf-8 -*-
import json
import os
import xml.etree.ElementTree as ET

EXPECTED_IDS = [
    "0.0",
    "1.1", "1.2", "1.3", "1.4",
    "2.1", "2.2", "2.3", "2.4", "2.5",
    "3.1", "3.2", "3.3",
    "4.1", "4.2", "4.3",
]


def load_question_ids(base_data_dir):
    q_ids = set()
    q_path = os.path.join(base_data_dir, "questions.json")
    if os.path.exists(q_path):
        with open(q_path, encoding="utf-8") as fq:
            q_ids |= {x["id"] for x in json.load(fq)}
    src_path = os.path.abspath(
        os.path.join(base_data_dir, "..", "..", "data-sources", "all_172_questions.json")
    )
    if os.path.exists(src_path):
        with open(src_path, encoding="utf-8") as fs:
            q_ids |= {x["id"] for x in json.load(fs).get("questions", [])}
    return q_ids


def main():
    base = os.path.join(os.path.dirname(__file__), "..", "data")
    with open(os.path.join(base, "library.json"), encoding="utf-8") as f:
        lib = json.load(f)

    q_ids = load_question_ids(base)

    assert lib["examMeta"]["length_minutes"] == 105
    assert len(lib["rebrandingDictionary"]) >= 14
    assert len(lib["studyPlanWeeks"]) == 6
    assert len(lib["officialChecklist"]) == 4
    assert len(lib["decisionMatrix"]) >= 28
    assert len(lib["caseStudies"]) >= 8
    assert len(lib["confusionPairs"]) >= 9

    topics = lib["topics"]
    got_ids = [t["id"] for t in topics]
    assert got_ids == EXPECTED_IDS, f"Expected topic IDs {EXPECTED_IDS}, got {got_ids}"

    for t in topics:
        tid = t["id"]
        assert t["sectionId"] in {"S0", "S1", "S2", "S3", "S4"}, f"Invalid sectionId on {tid}"
        assert len(t["weightLabel"]) > 0, f"Empty weightLabel on {tid}"
        assert len(t["title"]) > 5, f"Short title on {tid}"
        assert len(t["feynmanSummary"]) > 30, f"Short feynmanSummary on {tid}"
        assert 6 <= len(t["keyPoints"]) <= 9, f"Expected 6-9 keyPoints on {tid}, got {len(t['keyPoints'])}"
        svg = t["visualDiagramSvg"].strip()
        assert svg.startswith("<svg") and svg.endswith("</svg>"), f"Invalid SVG wrapper on {tid}"
        ET.fromstring(svg)  # Must parse as valid XML/SVG!
        tbl = t["comparisonTable"]
        assert len(tbl["headers"]) >= 2 and 3 <= len(tbl["rows"]) <= 5, f"Incomplete table on {tid}"
        assert len(t["spanishModernTerms"]) >= 3, f"Too few spanishModernTerms on {tid}"
        assert len(t["realCases"]) >= 2, f"Too few realCases on {tid}"
        assert len(t["examTraps"]) >= 2, f"Too few examTraps on {tid}"
        assert q_ids, "No reference question IDs loaded"
        assert t["pretestQuestionId"] in q_ids, f"Invalid pretestQuestionId {t['pretestQuestionId']} on {tid}"

    print("PASS: 16/16 Deep Library Sheets + valid XML Dual-Coding SVGs verified.")


if __name__ == "__main__":
    main()
