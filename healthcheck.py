import importlib
import sys

mods = ["streamlit", "pandas", "chromadb", "pypdf", "xlsxwriter", "fitz"]
failed = []
for m in mods:
    try:
        importlib.import_module(m)
    except Exception as e:
        failed.append((m, str(e)))

if failed:
    print("HEALTHCHECK_FAIL")
    for m, e in failed:
        print(f"- {m}: {e}")
    sys.exit(1)

print("HEALTHCHECK_OK")
