"""Adds 1Password's November 2026 incident to data/breaches.json. Safe to run once; refuses duplicates.

Run from the repository root:  python3 tools/batches/2026-12-1password.py
Then rebuild the pages:        python3 tools/build_pages.py
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "breaches.json"
d = json.loads(DATA.read_text(encoding="utf-8"))
URL = "https://1password.com/blog/update-on-nov-2026-security-incident"

company = {"name": "1Password", "aliases": ["AgileBits"], "website": "1password.com", "breaches": [{
  "title": "2026 breach of backend systems", "date": "2026-11", "status": "confirmed", "timing_unclear": True,
  "affected": "A subset of customers; 1Password did not give a number",
  "categories": ["Names", "Email addresses", "Account identifiers and sign-in times",
                 "Invitation and account recovery link tokens (some users)", "Public keys and other non-secret account data"],
  "description": "In November 2026 an attacker used an employee’s corporate GitHub account to get into 1Password’s source code and build systems, and pushed code to its backend that copied account information of some customers. 1Password said vaults and their contents were never accessed, it doesn’t store account passwords or Secret Keys, and the copied tokens can’t open an account on their own. It rotated its credentials, made recovery codes longer and finished notifying affected customers on 1 December.",
  "source_name": "1Password", "source_url": URL,
  "statement": {"title": "Update on a security incident involving 1Password’s backend systems", "url": URL},
  "disclosed": "2026-11", "outcomes": []}]}

assert company["name"].lower() not in {c["name"].lower() for c in d["companies"]}
d["companies"].append(company)
d["updated"] = "2026-12-06"
DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("added 1Password, now %d companies" % len(d["companies"]))
