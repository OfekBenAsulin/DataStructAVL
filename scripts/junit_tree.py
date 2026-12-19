import os
import re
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
ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")
EXC_RE = re.compile(r"^(?:[A-Za-z_][\w.]*(?:Error|Exception|Exit)|AssertionError)\b")


def clean(value: str) -> str:
    return ANSI_RE.sub("", value or "").strip()


def extract_failure_msg(elem: ET.Element) -> str:
    raw_lines = [clean(line) for line in (elem.text or "").splitlines() if clean(line)]
    e_lines = [re.sub(r"^E\s+", "", line).strip() for line in raw_lines if re.match(r"^E\s+", line)]

    # Prefer the actual assertion or exception summary over "+ where ..." helper lines.
    for line in reversed(e_lines):
        if line.startswith("assert ") or EXC_RE.match(line):
            return line

    for line in reversed(e_lines):
        if not line.startswith("+") and not line.startswith("where "):
            return line

    attr_msg = clean(elem.attrib.get("message", ""))
    if attr_msg:
        attr_lines = [clean(line) for line in attr_msg.splitlines() if clean(line)]
        for line in reversed(attr_lines):
            if line.startswith("assert ") or EXC_RE.match(line):
                return line
        return attr_lines[-1]

    return e_lines[-1] if e_lines else (raw_lines[-1] if raw_lines else "failed")


root = ET.parse(xml_path).getroot()
suites = [root] if root.tag == "testsuite" else list(root.findall("testsuite"))

grouped = defaultdict(list)
passed = failed = skipped = 0

for suite in suites:
    for case in suite.findall("testcase"):
        cls = case.attrib.get("classname", "tests")
        name = case.attrib.get("name", "")
        fail = case.find("failure") if case.find("failure") is not None else case.find("error")
        skip = case.find("skipped")

        if fail is not None:
            failed += 1
            msg = extract_failure_msg(fail)
            grouped[cls].append(("FAIL", name, msg))
        elif skip is not None:
            skipped += 1
            msg = clean(skip.attrib.get("message", ""))
            grouped[cls].append(("SKIP", name, msg))
        else:
            passed += 1
            grouped[cls].append(("PASS", name, ""))

print(f"Passed: {passed} | Failed: {failed} | Skipped: {skipped}")
items = list(grouped.items())

for i, (cls, cases) in enumerate(items):
    last = i == len(items) - 1
    cls_branch = "└── " if last else "├── "
    has_fail = any(status == "FAIL" for status, _, _ in cases)
    badge = f"{RED}[X]{RESET}" if has_fail else f"{GREEN}[OK]{RESET}"
    print(f"{cls_branch}{cls} {badge}")

    pad = "    " if last else "│   "