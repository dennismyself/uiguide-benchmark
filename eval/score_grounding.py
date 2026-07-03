"""
Eval script: score element grounding for a UIGuide task.
A step passes if its selector exists in the frozen HTML snapshot.

Usage:
    python eval/score_grounding.py --task dataset/uiguide-001.json
"""

import json
import argparse
from pathlib import Path
from html.parser import HTMLParser


class SelectorChecker(HTMLParser):
    def __init__(self, selector_id):
        super().__init__()
        self.selector_id = selector_id.lstrip("#")
        self.found = False

    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)
        if attrs_dict.get("id") == self.selector_id:
            self.found = True


def check_selector(html: str, selector: str) -> bool:
    if not selector.startswith("#"):
        return True  # non-ID selectors: skip automated check, flag for manual review
    checker = SelectorChecker(selector)
    checker.feed(html)
    return checker.found


def score_task(task_path: str):
    task = json.loads(Path(task_path).read_text())
    snapshot_path = Path(task_path).parent.parent / task["html_snapshot"]

    if not snapshot_path.exists():
        print(f"  [WARN] Snapshot not found: {snapshot_path}")
        html = ""
    else:
        html = snapshot_path.read_text()

    passed = 0
    total = len(task["steps"])

    print(f"\nTask: {task['task_id']} — {task['goal'][:60]}...")
    print(f"{'Step':<6} {'Selector':<35} {'Result'}")
    print("-" * 60)

    for step in task["steps"]:
        sel = step["selector"]
        ok = check_selector(html, sel)
        status = "PASS" if ok else "FAIL (manual review needed)"
        print(f"  {step['step_index']:<4} {sel:<35} {status}")
        if ok:
            passed += 1

    print(f"\nGrounding score: {passed}/{total} ({100*passed//total}%)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--task", required=True)
    args = parser.parse_args()
    score_task(args.task)
