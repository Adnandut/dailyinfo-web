# LiteParse PDF extraction for the DailyInfo bot (called from Node).
# Usage: python liteparse-extract.py <pdf-path>
# Prints markdown to stdout. Exits 3 if the package is unavailable.
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

try:
    import liteparse
except ImportError:
    sys.exit(3)

pdf_path = sys.argv[1]
lp = liteparse.LiteParse(output_format="markdown", quiet=True)
result = lp.parse(pdf_path)
pages = result.pages if hasattr(result, "pages") else result
parts = []
for page in pages:
    for attr in ("markdown", "md", "text", "content"):
        if hasattr(page, attr):
            value = getattr(page, attr)
            if value:
                parts.append(value)
            break
print("\n\n".join(parts))
