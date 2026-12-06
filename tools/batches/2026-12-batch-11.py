"""Batch 11 (December 2026): car insurers fined in New York, and US health-sector breaches settled with HHS.

Run from the repository root:  python3 tools/batches/2026-12-batch-11.py
Then rebuild the pages:        python3 tools/build_pages.py
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "breaches.json"
d = json.loads(DATA.read_text(encoding="utf-8"))

def co(name, website, aliases, **b):
    b.setdefault("status", "confirmed")
    b.setdefault("statement", None)
    b.setdefault("outcomes", [])
    return {"name": name, "aliases": aliases, "website": website, "breaches": [b]}

NYAG = "New York State Attorney General"
NYAG_URL = "https://ag.ny.gov/press-release/2025/attorney-general-james-secures-142-million-car-insurance-companies-over-data"
HHS = "US Department of Health and Human Services, Office for Civil Rights"
HHS4 = "https://www.hhs.gov/press-room/ocr-settles-four-ransomware-investigations.html"
DL = ["Driver’s licence numbers", "Dates of birth (some people)"]

def insurer(name, website, aliases, amount, affected, extra=""):
    return co(name, website, aliases,
      title="Attacks on the online quote tool", date="2020", timing_unclear=True, affected=affected, categories=DL,
      description=("Attackers abused " + name + "’s online car insurance quote tool, which filled in people’s details automatically from data bought from data brokers, to collect driver’s licence numbers. "
                   + extra + "Stolen licence numbers were used for fraud, such as fake unemployment claims. In 2025 " + name + " settled with New York’s Attorney General and financial regulator, as one of eight insurers that together paid more than $33 million."),
      source_name=NYAG, source_url=NYAG_URL,
      outcomes=[{"kind": "settlement", "text": amount, "year": 2025}])

AFF = "New Yorkers among the more than 825,000 affected across eight insurers"
new = [
 insurer("Liberty Mutual", "libertymutual.com", ["Liberty Mutual Insurance"], "Paid $2 million to New York’s Attorney General and $2.7 million to its financial regulator", AFF),
 insurer("American Family Insurance", "amfam.com", ["American Family", "Midvale Indemnity", "Midvale Home & Auto"], "Paid $2.8 million to New York’s Attorney General, plus a penalty to its financial regulator", AFF),
 insurer("Infinity Insurance", "infinityauto.com", ["Infinity Auto Insurance", "Infinity"], "Paid $2 million to New York’s Attorney General, plus a penalty to its financial regulator", AFF,
         "Its tool had shown this information in plain text since it was launched in 2015. "),
 insurer("Farmers Insurance", "farmers.com", ["Farmers Insurance Exchange", "Farmers"], "Paid $1.3 million to New York’s Attorney General, plus a penalty to its financial regulator", AFF),
 insurer("Hagerty", "hagerty.com", ["Hagerty Insurance Agency"], "Paid $1.3 million to New York’s Attorney General, plus a penalty to its financial regulator", AFF),
 insurer("The Hartford", "thehartford.com", ["Hartford", "Hartford Fire Insurance", "The Hartford Insurance Group"], "Paid $815,000 to New York’s Attorney General, plus a penalty to its financial regulator", AFF),
 insurer("Metromile", "metromile.com", [], "Settled with New York’s Attorney General and financial regulator", "About 90,000 New Yorkers in a single attack"),
 insurer("State Auto", "stateauto.com", ["State Auto Mutual Insurance", "State Automobile Mutual"], "Settled with New York’s Attorney General and financial regulator", "More than 100,000 New Yorkers",
         "The automatic fill-in stayed switched on until April 2021, after the attack had started. "),

 co("National General", "nationalgeneral.com", ["Allstate", "National General Insurance"],
  title="Two attacks on the online quote tool", date="2020", timing_unclear=True, affected="About 199,000 people, including more than 165,000 New Yorkers",
  categories=["Driver’s licence numbers"],
  description="National General’s online car insurance quote sites showed full driver’s licence numbers in plain text. Attackers used this in 2020, which the company didn’t tell anyone about, and again in 2021. New York’s Attorney General sued National General and its owner Allstate in 2025, saying they failed to protect the data and to notify people. The lawsuit’s claims have not yet been decided.",
  source_name=NYAG, source_url="https://ag.ny.gov/press-release/2025/attorney-general-james-sues-national-general-and-allstate-insurance-failing",
  outcomes=[{"kind": "court", "text": "Sued by New York’s Attorney General (not yet decided)", "year": 2025}]),

 co("Lehigh Valley Health Network", "lvhn.org", ["LVHN", "Lehigh Valley Physician Group", "Delta Medix"],
  title="2023 ransomware attack on a hospital network", date="2023-02", affected="248,359 people",
  categories=["Names", "Home addresses", "Dates of birth", "Social Security numbers", "Driver’s licence numbers", "Bank account and financial details", "Medical diagnoses, lab results and treatment", "Medical photos of cancer patients during treatment"],
  description="In February 2023 ransomware attackers got into systems of a doctors’ practice owned by Lehigh Valley Health Network in Pennsylvania and published stolen data on the dark web, including sensitive photos of cancer patients receiving radiation treatment. The US health department found it had not properly assessed its risks and notified people late. It paid $800,000 in 2026.",
  source_name=HHS, source_url="https://www.hhs.gov/press-room/hhs-ocr-settles-ransomware-investigation-lehigh-valley-health-network.html",
  disclosed="2023-02",
  outcomes=[{"kind": "settlement", "text": "Paid $800,000 to the US health department", "year": 2026}]),

 co("Electrostim Medical Services", "emsi.net", ["EMSI"],
  title="2023 ransomware attack on a medical device supplier", date="2023-04", affected="542,990 people",
  categories=["Names", "Home addresses", "Demographic details", "Medical diagnoses and medications"],
  description="From April to May 2023 ransomware attackers were inside the network of Electrostim Medical Services, a US supplier of medical devices. Patient data of 542,990 people may have been accessed. The US health department found it had never properly assessed its security risks, and it paid $100,000 in 2026.",
  source_name=HHS, source_url="https://www.hhs.gov/press-room/hhs-ocr-settles-ransomware-investigation-electrostim-medical-services.html",
  disclosed="2023-12",
  outcomes=[{"kind": "settlement", "text": "Paid $100,000 to the US health department", "year": 2026}]),

 co("Ambry Genetics", "ambrygen.com", ["Ambry"],
  title="2020 phishing attack on a genetic testing company", date="2020-01", affected="About 225,000 people",
  categories=["Genetic testing and health information"],
  description="In January 2020 a phishing attack gave someone access to an employee email account at Ambry Genetics, a US genetic testing company, with health information of about 225,000 people. The US health department found Ambry had not properly assessed its risks or removed staff access when needed, and it paid $700,000 in 2026.",
  source_name=HHS, source_url="https://www.hhs.gov/press-room/hhs-office-civil-rights-settles-hipaa-investigation-ambry-genetics-phishing-attack-affecting-225000-individuals.html",
  disclosed="2020-03",
  outcomes=[{"kind": "settlement", "text": "Paid $700,000 to the US health department", "year": 2026}]),

 co("OSF HealthCare", "osfhealthcare.org", ["OSF Healthcare System"],
  title="2021 ransomware attack on a hospital system", date="2021-04", affected="53,907 people",
  categories=["Patient health information"],
  description="In April 2021 OSF HealthCare, a hospital system in Illinois and Michigan, found ransomware on its files, and the attackers took patient data of 53,907 people. The US health department found it had not properly assessed its risks and notified people late. It paid $552,250 in 2026.",
  source_name=HHS, source_url="https://www.hhs.gov/press-room/hhs-ocr-settles-ransomware-investigation-with-healthcare-system.html",
  outcomes=[{"kind": "settlement", "text": "Paid $552,250 to the US health department", "year": 2026}]),

 co("Assured Imaging", "assuredimaging.com", [],
  title="Ransomware attack on a mammography provider", date="2020", timing_unclear=True, affected="244,813 people",
  categories=["Patient health information"],
  description="A ransomware attack hit Assured Imaging, a US provider of mobile mammography and imaging services, affecting patient data of 244,813 people. It settled with the US health department in 2026, paying $375,000.",
  source_name=HHS, source_url=HHS4,
  outcomes=[{"kind": "settlement", "text": "Paid $375,000 to the US health department", "year": 2026}]),

 co("Consociate Health", "consociate.com", ["Consociate"],
  title="Ransomware attack on a health plan administrator", date="2020", timing_unclear=True, affected="About 136,539 people",
  categories=["Health plan member information"],
  description="A ransomware attack hit Consociate Health, a US administrator of employer health plans, affecting data of about 136,539 people. It settled with the US health department in 2026, paying $225,000.",
  source_name=HHS, source_url=HHS4,
  outcomes=[{"kind": "settlement", "text": "Paid $225,000 to the US health department", "year": 2026}]),

 co("Axia Women’s Health", "axiawh.com", ["Axia Womens Health", "Regional Women's Health Group"],
  title="Ransomware attack on women’s health practices", date="2020", timing_unclear=True, affected="37,989 people",
  categories=["Patient health information"],
  description="A ransomware attack hit Regional Women’s Health Group, part of Axia Women’s Health, a US network of women’s health practices, affecting patient data of 37,989 people. It settled with the US health department in 2026, paying $320,000.",
  source_name=HHS, source_url=HHS4,
  outcomes=[{"kind": "settlement", "text": "Paid $320,000 to the US health department", "year": 2026}]),

 co("Syracuse ASC", "syracuseasc.com", [],
  title="Ransomware attack on a surgery centre", date="2021", timing_unclear=True, affected="24,891 people",
  categories=["Patient health information"],
  description="PYSA ransomware hit Syracuse ASC, an outpatient surgery centre in New York, affecting patient data of 24,891 people. The US health department found it had not properly assessed its risks and notified people late. It paid $250,000 in 2025.",
  source_name=HHS, source_url="https://www.hhs.gov/press-room/ocr-hipaa-racap-syracuse-asc.html",
  outcomes=[{"kind": "settlement", "text": "Paid $250,000 to the US health department", "year": 2025}]),

 co("Comstar", "comstarllc.com", ["Comstar LLC"],
  title="2022 ransomware attack on an ambulance billing company", date="2022-03", affected="585,621 people",
  categories=["Clinical and patient information"],
  description="In March 2022 an intruder got into the network of Comstar, which handles billing for more than 70 US ambulance and health services, and went unnoticed for a week. Clinical data of 585,621 people was affected. The US health department found it had not properly assessed its risks, and it paid $75,000 in 2025.",
  source_name=HHS, source_url="https://www.hhs.gov/press-room/hhs-hipaa-comstar-agreement.html",
  outcomes=[{"kind": "settlement", "text": "Paid $75,000 to the US health department", "year": 2025}]),

 co("BST & Co. CPAs", "bstco.com", ["BST"],
  title="2019 ransomware attack on an accounting firm", date="2019-12", affected="Patients of a health care client; no total given",
  categories=["Patient health information held for a client"],
  description="In December 2019 ransomware infected part of the network of BST & Co., a New York accounting firm, affecting health information it held for a medical client. The US health department found it had not properly assessed its risks, and it paid $175,000 in 2025.",
  source_name=HHS, source_url="https://www.hhs.gov/press-room/hhs-ocr-bst-hipaa-settlement.html",
  outcomes=[{"kind": "settlement", "text": "Paid $175,000 to the US health department", "year": 2025}]),
]

have = {c["name"].lower() for c in d["companies"]}
for c in new:
    assert c["name"].lower() not in have, "already in the database: " + c["name"]
d["companies"] += new
d["updated"] = "2026-12-06"
DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("added %d companies, now %d" % (len(new), len(d["companies"])))
