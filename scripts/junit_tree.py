import os
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

xml_path = Path(sys.argv[1] if len(sys.argv) > 1 else "reports/junit.xml")
if not xml_path.exists():
    sys.exit(0)

GREEN = "\033[32m"
RED = "\033[31m"
YELLOW = "\033[33m"
RESET = "\033[0m"


def get_msg(elem):
    if elem is None:
        return "failed"
    text = (elem.text or "").strip()
    if text:
        lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
        for ln in reversed(lines):
            if ln.startswith("E "):
                cleaned = ln[2:].strip()
                if not cleaned.startswith("+") and not cleaned.startswith("where "):
                    return cleaned
        for ln in reversed(lines):
            if "Error:" in ln or ln.startswith("assert "):
                return ln
        return lines[-1]
    attr = (elem.attrib.get("message") or "").strip()
    return attr.splitlines()[-1].strip() if attr else "failed"


root = ET.parse(xml_path).getroot()
suites = [root] if root.tag == "testsuite" else list(root.findall("testsuite"))

grouped = defaultdict(list)
passed = failed = skipped = 0

for suite in suites:
    for case in suite.findall("testcase"):
        cls = case.attrib.get("classname", "tests")
        name = case.attrib.get("name", "")
        fail = case.find("failure")
        if fail is None:
            fail = case.find("error")
        skip = case.find("skipped")

        if fail is not None:
            failed += 1
            grouped[cls].append(("FAIL", name, get_msg(fail)))
        elif skip is not None:
            skipped += 1
            msg = (skip.attrib.get("message") or "").strip()
            grouped[cls].append(("SKIP", name, msg))
        else:
            passed += 1
            grouped[cls].append(("PASS", name, ""))

print(f"Passed: {passed} | Failed: {failed} | Skipped: {skipped}")
items = list(grouped.items())

for i, (cls, cases) in enumerate(items):
    last = i == len(items) - 1
    cls_branch = "└── " if last else "├── "
    has_fail = any(s == "FAIL" for s, _, _ in cases)
    badge = f"{RED}[X]{RESET}" if has_fail else f"{GREEN}[OK]{RESET}"
    print(f"{cls_branch}{cls} {badge}")

    pad = "    " if last else "│   "
    for j, (status, name, msg) in enumerate(cases):
        t_last = j == len(cases) - 1
        branch = "└── " if t_last else "├── "
        if status == "PASS":
            print(f"{pad}{branch}{name}() {GREEN}[OK]{RESET}")
        elif status == "SKIP":
            suffix = f" ({msg})" if msg else ""
            print(f"{pad}{branch}{name}() {YELLOW}[SKIP]{RESET}{suffix}")
        else:
            print(f"{pad}{branch}{name}() {RED}[X] {msg}{RESET}")

summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
if summary_path:
    md = [
        f"**Passed:** {passed} | **Failed:** {failed} | **Skipped:** {skipped}",
        "",
        "### Pytest Results",
        "",
        "| Test | Status | Details |",
        "| --- | --- | --- |",
    ]
    for cls, cases in items:
        for status, name, msg in cases:
            safe_msg = msg.replace("|", "\\|")
            md.append(f"| `{cls}.{name}` | {status} | {safe_msg} |")
    with open(summary_path, "a", encoding="utf-8") as fh:
        fh.write("\n".join(md) + "\n")