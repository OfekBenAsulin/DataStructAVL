import re
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

xml_path = Path(sys.argv[1] if len(sys.argv) > 1 else "reports/junit.xml")
if not xml_path.exists():
    sys.exit(0)

GREEN, RED, YELLOW, RESET = "\033[32m", "\033[31m", "\033[33m", "\033[0m"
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
            text = (fail.text or "").splitlines()
            msg = next((re.sub(r"^\s*E\s+", "", l).strip() for l in reversed(text) if re.match(r"^\s*E\s+", l)), "")
            if not msg:
                msg = (fail.attrib.get("message") or "failed").splitlines()[-1].strip()
            grouped[cls].append(("FAIL", name, msg))
        elif skip is not None:
            skipped += 1
            grouped[cls].append(("SKIP", name, (skip.attrib.get("message") or "").strip()))
        else:
            passed += 1
            grouped[cls].append(("PASS", name, ""))

print(f"Passed: {passed} | Failed: {failed} | Skipped: {skipped}")
items = list(grouped.items())
for i, (cls, cases) in enumerate(items):
    last = i == len(items) - 1
    badge = f"{RED}[X]{RESET}" if any(s == "FAIL" for s, _, _ in cases) else f"{GREEN}[OK]{RESET}"
    print(f"{'\\-- ' if last else '|-- '}{cls} {badge}")
    pad = "    " if last else "|   "
    for j, (status, name, msg) in enumerate(cases):
        tlast = j == len(cases) - 1
        branch = "\\-- " if tlast else "+-- "
        if status == "PASS":
            print(f"{pad}{branch}{name}() {GREEN}[OK]{RESET}")
        elif status == "SKIP":
            print(f"{pad}{branch}{name}() {YELLOW}[SKIP]{RESET} {msg}")
        else:
            print(f"{pad}{branch}{name}() {RED}[X] {msg}{RESET}")