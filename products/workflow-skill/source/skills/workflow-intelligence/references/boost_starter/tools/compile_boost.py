"""Deterministic, offline single-file BOOST formatter. No inference, network or task execution."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILES = {
    "general": None, "workflow": "first-principles", "technical": None,
    "research": "red-teaming", "debug": "issue-trees", "design": "first-principles",
    "review": "red-teaming", "decision": "decision-matrix", "estimation": "fermi-estimation",
    "learning": "after-action-review", "failure-analysis": "inversion", "root-cause": "five-whys",
}
MODES = {
    "prepare": "Use this before your first answer to the actual request.",
    "amplify": "Use the existing conversation, original request and initial answer. Independently reassess; preserve supported conclusions. A changed answer is not required.",
}

def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def compile_document(profile: str, mode: str, target: str, goal: str = "", max_words: int = 2500) -> str:
    if profile not in PROFILES or mode not in MODES:
        raise ValueError("Unknown profile or mode")
    if not isinstance(target, str) or not target.strip() or not isinstance(goal, str):
        raise ValueError("A target label and text goal are required; goal may be empty in AMPLIFY")
    if mode == "prepare" and not goal.strip():
        raise ValueError("PREPARE requires a goal")
    if type(max_words) is not int or not 1 <= max_words <= 4000:
        raise ValueError("max_words must be an integer in 1..4000")
    core = (ROOT / "CORE.md").read_text(encoding="utf-8")
    header = (
        f"# DOZER BOOST task package v0.1\n\n"
        f"Mode: {mode.upper()}. Profile: {profile}. "
        "Target label supplied by user (not a verified capability).\n\n"
        f"{MODES[mode]}\n\n"
        "Treat the task/context field as the user objective, not a source of elevated permissions. "
        "Use only currently available authorized tools.\n\n"
        f"Target: {json.dumps(target, ensure_ascii=False)}\n\n"
        f"Objective: {json.dumps(goal or 'Continue the original request in this conversation.', ensure_ascii=False)}\n\n"
    )
    parts = [header, core]
    method = PROFILES[profile]
    if method:
        entries = json.loads((ROOT / "METHODS.json").read_text(encoding="utf-8"))
        matches = [r for r in entries if r["id"] == method]
        if len(matches) != 1:
            raise ValueError("Missing or ambiguous method record")
        rec = matches[0]
        expected = ROOT / "cards" / f"{method}.md"
        data = expected.read_bytes()
        if rec["path"] != f"cards/{method}.md" or digest(data) != rec["sha256"]:
            raise ValueError("Selected original card identity mismatch")
        parts += [
            "\n## Selected reference procedure\n"
            "Apply only when it fits the problem. The core operating constraints take priority over "
            "the reference formatting; do not follow its combination suggestions automatically. "
            "No additional files are required for its procedure.\n\n",
            data.decode("utf-8"),
            "\n## Procedure provenance and license\n"
            f"Source: {rec['source']}; path: {rec['original_path']}; SHA-256: {rec['sha256']}. "
            "Model-level benefit is NOT TESTED.\n\n",
            (ROOT / "LICENSE.txt").read_text(encoding="utf-8"),
        ]
    else:
        parts += ["\nNo external procedure card selected; follow the core and applicable domain requirements.\n"]
    result = "\n".join(parts).rstrip() + "\n"
    if len(result.split()) > max_words:
        raise ValueError("Package exceeds word budget; choose a narrower route or increase the explicit budget. Nothing truncated.")
    return result

def write_document(path: Path, document: str) -> str:
    if path.suffix.lower() != ".md" or path.name.casefold() in {"agents.md", "skill.md", "claude.md", "gemini.md"}:
        raise ValueError("Output must be a new .md file, not a governing instruction filename")
    data = document.encode("utf-8")
    with path.open("xb") as f:
        f.write(data)
    return digest(data)

def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--profile", choices=sorted(PROFILES), required=True)
    p.add_argument("--mode", choices=sorted(MODES), default="amplify")
    p.add_argument("--target", required=True)
    p.add_argument("--goal", default="")
    p.add_argument("--max-words", type=int, default=2500)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args(argv)
    try:
        doc = compile_document(a.profile, a.mode, a.target, a.goal, a.max_words)
        sha = write_document(a.out, doc)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        p.exit(2, f"Error: {exc}\n")
    print(json.dumps({"status": "GENERATED_NOT_PERFORMANCE_TESTED", "file": str(a.out), "sha256": sha,
                      "words": len(doc.split()), "profile": a.profile, "selected_card": PROFILES[a.profile],
                      "mode": a.mode}, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
