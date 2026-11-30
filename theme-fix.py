import os
import re
from pathlib import Path

output_dir = Path(
    os.environ.get("QUARTO_PROJECT_OUTPUT_DIR", "_site")
)

pattern = re.compile(
    r"if\s*\(navigator\.userAgent\.indexOf\('Safari'\)\s*>\s*0"
    r"\s*&&\s*navigator\.userAgent\.indexOf\('Chrome'\)\s*==\s*-1\)"
    r'\s*\{\s*manageTransitions\("body", false\);'
    r"\s*window\.scrollTo\(0,\s*1\);"
    r"\s*setTimeout\(\(\)\s*=>\s*\{"
    r"\s*window\.scrollTo\(0,\s*0\);"
    r'\s*manageTransitions\("body", true\);'
    r"\s*\},\s*40\);\s*\}"
)

for path in output_dir.rglob("*.html"):
    original = path.read_text(encoding="utf-8")
    patched, count = pattern.subn(
        lambda match: re.sub(
            r"window\.scrollTo\(0,\s*[01]\);",
            "",
            match.group(0)
        ),
        original
    )

    if count == 1:
        path.write_text(patched, encoding="utf-8")
        print(f"[Theme fix] Patched: {path}")
    else:
        print(f"[Theme fix] Skipped: {path} ({count} matches)")