"""Batch 12 (December 2026): consumer brands. Some records cite established news outlets because the company
confirmed the breach publicly but did not publish a statement we could link (see the Data sources page).

Run from the repository root:  python3 tools/batches/2026-12-batch-12.py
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

new = [
 co("VF Corporation", "vfc.com", ["VF Corp", "The North Face", "Vans", "Timberland", "Supreme", "Dickies"],
  title="2023 cyber attack on a fashion group", date="2023-12", affected="About 35.5 million consumers",
  categories=["Consumer personal data (VF says it holds no Social Security, bank or card numbers)"],
  description="On 13 December 2023 VF Corporation, owner of The North Face, Vans, Timberland and Supreme, found attackers in its systems; they encrypted some systems and stole data. VF estimated personal data of about 35.5 million consumers was taken. It said it doesn’t store consumers’ Social Security numbers, bank or card details, and found no sign passwords were taken.",
  source_name="VF Corporation filing (US Securities and Exchange Commission)",
  source_url="https://www.sec.gov/Archives/edgar/data/103379/000119312524010243/d641969d8ka.htm",
  disclosed="2023-12"),

 co("Aflac", "aflac.com", ["Aflac Incorporated"],
  title="2025 cyber attack on an insurer", date="2025-06", affected="Customers, beneficiaries, employees and agents in the US; no total in this notice",
  categories=["Names", "Contact details", "Insurance claims information", "Health information", "Social Security numbers"],
  description="On 12 June 2025 Aflac, a large US insurer, found an intruder in its network who had used social engineering to get in. Aflac stopped it within hours, but files with claims, health information and Social Security numbers of customers, beneficiaries, employees and agents may have been taken. It offered affected people two years of free credit and medical identity monitoring.",
  source_name="Aflac", source_url="https://newsroom.aflac.com/2025-06-20-Aflac-Incorporated-Discloses-Cybersecurity-Incident",
  statement={"title": "Aflac Incorporated Discloses Cybersecurity Incident", "url": "https://newsroom.aflac.com/2025-06-20-Aflac-Incorporated-Discloses-Cybersecurity-Incident"},
  disclosed="2025-06"),

 co("Kering", "kering.com", ["Gucci", "Balenciaga", "Alexander McQueen", "Brioni"],
  title="2025 theft of luxury brand customer data", date="2025-06", affected="Kering gave no total; reports put it at about 7.4 million email addresses",
  categories=["Names", "Email addresses", "Phone numbers", "Home addresses", "Total amount spent in stores"],
  description="In June 2025 an attacker got temporary access to systems of Kering, owner of Gucci, Balenciaga and Alexander McQueen, and took customer data from some of its brands. Kering confirmed it in September 2025, said no card, bank or ID numbers were involved, refused to pay a ransom and reported it to data protection authorities.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2025/09/15/company-that-owns-gucci-balenciaga-other-brands-confirms-hack",
  disclosed="2025-09"),

 co("Dior", "dior.com", ["Christian Dior"],
  title="2025 theft of client data", date="2025-01", affected="Dior gave no total",
  categories=["Names", "Contact details", "Home addresses", "Dates of birth", "Passport and government ID numbers", "Social Security numbers (a small number of US clients)"],
  description="An attacker got into a Dior client database in January 2025; Dior found out in May. Client names, contact details and addresses were taken, and later notices said passport and ID numbers, and for a small number of US clients Social Security numbers, were involved too. Dior said no payment information was taken.",
  source_name="The Register", source_url="https://www.theregister.com/2025/07/24/eau_no_dior_tells_customers/",
  disclosed="2025-05"),

 co("Louis Vuitton", "louisvuitton.com", ["LV"],
  title="2025 theft of customer data", date="2025-07", timing_unclear=True, affected="Customers in several countries; no total given",
  categories=["Names", "Contact details", "Purchase history"],
  description="In July 2025 Louis Vuitton said customer data had been accessed in the UK, South Korea, Turkey, Italy and Sweden, in a series of attacks on luxury brands. It said financial details were not among the data taken.",
  source_name="TechRadar", source_url="https://www.techradar.com/pro/security/louis-vuitton-says-customer-data-was-leaked-following-cyberattack",
  disclosed="2025-07"),

 co("Pandora", "pandora.net", ["Pandora Jewelry", "Pandora Jewellery"],
  title="2025 theft through a third-party platform", date="2025-08", timing_unclear=True, affected="Pandora gave no total",
  categories=["Names", "Email addresses"],
  description="In August 2025 the Danish jewellery brand Pandora said attackers had taken customer names and email addresses from a third-party platform it used to store customer data. It said passwords and card details were not taken and it had seen no misuse.",
  source_name="TechRadar", source_url="https://www.techradar.com/pro/security/pandora-confirms-data-breach-customer-data-stolen-heres-what-we-know",
  disclosed="2025-08"),

 co("Chanel", "chanel.com", [],
  title="2025 theft from a customer database", date="2025-08", affected="Some US clients who contacted client care; no total given",
  categories=["Names", "Email addresses", "Home addresses", "Phone numbers"],
  description="In August 2025 Chanel confirmed that a database at a third-party service provider holding details of some US clients who had contacted its client care team was accessed. It was part of a wave of attacks on companies’ Salesforce customer systems.",
  source_name="PYMNTS", source_url="https://www.pymnts.com/cybersecurity/2025/pandora-and-chanel-customer-data-leaked-in-breach/",
  disclosed="2025-08"),

 co("Co-op", "coop.co.uk", ["Co-operative Group", "The Co-operative"],
  title="2025 cyber attack on a UK retailer", date="2025-04", affected="All 6.5 million members",
  categories=["Names", "Home addresses", "Contact details"],
  description="In April 2025 attackers hit the Co-op, the UK retailer, which shut down parts of its IT systems; some shelves went empty. In July its CEO confirmed that data of all 6.5 million members had been taken: names, addresses and contact details, but no financial or transaction data. The attack cut sales by about £206 million.",
  source_name="The Register", source_url="https://theregister.com/2025/07/16/coop_data_stolen/",
  disclosed="2025-04"),

 co("Dell", "dell.com", ["Dell Technologies"],
  title="2024 theft of customer purchase data", date="2024", timing_unclear=True, affected="Dell didn’t confirm a number; the attacker claimed 49 million records",
  categories=["Names", "Home addresses", "Dell hardware and order details"],
  description="In May 2024 Dell told customers that a database with names, addresses and details of Dell purchases had been accessed. An attacker offered 49 million records for sale, which Dell didn’t confirm. Dell said no financial details, email addresses or phone numbers were included.",
  source_name="ITPro", source_url="https://www.itpro.com/security/data-breaches/dell-says-data-breach-affecting-49-million-customers-poses-no-significant-risk",
  disclosed="2024-05"),

 co("Air India", "airindia.com", [],
  title="2021 breach at its passenger system supplier SITA", date="2021-02", affected="About 4.5 million passengers worldwide",
  categories=["Names", "Dates of birth", "Contact details", "Passport information", "Ticket information", "Frequent flyer details", "Payment card details (no security codes)"],
  description="Attackers broke into SITA, which ran Air India’s passenger service system, and took passenger data registered between 2011 and 2021. Air India said about 4.5 million passengers worldwide were affected, and that card security codes were not held by SITA. It told passengers five weeks after it was informed.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2021/05/23/air-india-passenger-data-breach-reveals-sita-hack-worse-than-first-thought",
  disclosed="2021-05"),

 co("Star Health", "starhealth.in", ["Star Health Insurance", "Star Health and Allied Insurance"],
  title="2024 theft of health insurance data", date="2024", timing_unclear=True, affected="The hacker claimed 31 million customers; Star Health gave no total",
  categories=["Names", "Phone numbers", "Home addresses", "Tax ID numbers (PAN)", "Medical diagnoses", "Insurance policies and claims"],
  description="In 2024 a hacker offered data on Star Health, India’s largest health insurer, for sale, including medical diagnoses and claims, and claimed it covered 31 million customers. Star Health confirmed a targeted cyber attack with unauthorised access to certain data, sued the hacker and Telegram, and reported it to the authorities.",
  source_name="The Register", source_url="https://www.theregister.com/2024/10/11/star_health_breach/",
  disclosed="2024-10",
  outcomes=[{"kind": "court", "text": "Star Health sued Telegram and the hacker in an Indian court", "year": 2024}]),

 co("Tokopedia", "tokopedia.com", [],
  title="2020 theft of user accounts", date="2020-03", affected="Almost 91 million accounts (company estimate)",
  categories=["Names", "Email addresses", "Phone numbers", "Dates of birth", "Hashed passwords"],
  description="In March 2020 attackers took user data from Tokopedia, one of Indonesia’s biggest online marketplaces, and offered it for sale. Its CEO said almost 91 million accounts were affected and that passwords stayed protected. A consumer group sued Tokopedia and the communications ministry.",
  source_name="The Jakarta Post", source_url="https://www.thejakartapost.com/news/2020/05/04/tokopedia-data-breach-exposes-vulnerability-of-personal-data",
  disclosed="2020-05",
  outcomes=[{"kind": "court", "text": "Sued by an Indonesian consumer group", "year": 2020}]),

 co("Lotte Card", "lottecard.co.kr", [],
  title="2025 hack of a credit card company", date="2025-08", affected="About 2.97 million customers",
  categories=["Names", "Dates of birth", "Phone numbers", "Home addresses", "Card numbers", "Card security codes (about 280,000 customers)", "Transaction details"],
  description="In August 2025 attackers got into Lotte Card, a South Korean card issuer, and took about 200 GB of data on 2.97 million customers, about 30% of its customers. For 280,000 people this included card security codes, and their cards were reissued. Lotte Card apologised publicly.",
  source_name="The Korea Times", source_url="https://www.koreatimes.co.kr/amp/business/banking-finance/20250918/lotte-card-apologizes-for-data-breach-affecting-nearly-3-mil-customers",
  disclosed="2025-09"),

 co("Kakao", "kakaocorp.com", ["KakaoTalk"],
  title="2023 leak of KakaoTalk open chat users’ data", date="2023", timing_unclear=True, affected="At least 65,710 users",
  categories=["Personal information of open chat users", "Phone numbers"],
  description="Hackers used unencrypted temporary IDs in KakaoTalk’s open chat rooms to work out users’ personal information, and data of hundreds of users was sold. Kakao knew but didn’t report it or tell users. South Korea’s data protection commission fined it 15.1 billion won (about US$11 million) in 2024, then a record, and Kakao lost its court challenge.",
  source_name="The Korea Times", source_url="https://www.koreatimes.co.kr/amp/business/companies/20240523/korean-company-kakao-fined-record-11-million-for-leak-of-open-chat-users-personal-data",
  outcomes=[{"kind": "fine", "text": "Fined 15.1 billion won by South Korea’s data protection commission", "year": 2024},
            {"kind": "court", "text": "Kakao lost its court challenge to the fine", "year": 2026}]),

 co("NTT West", "ntt-west.co.jp", ["NTT Business Solutions", "Nippon Telegraph and Telephone West"],
  title="Contractor sold customer data for ten years", date="2013-07", affected="About 9.28 million people",
  categories=["Names", "Home addresses", "Phone numbers", "Payment card details (81 cases)"],
  description="A temporary worker at an NTT West subsidiary who maintained a call centre system stole and sold customer data of the company’s business clients from around 2013 until 2023. About 9.28 million people were affected. The worker was arrested, the NTT West president stepped down, and Japan’s privacy regulator issued corrective recommendations.",
  source_name="The Japan Times", source_url="https://japantimes.co.jp/business/2023/10/18/companies/ntt-information-leak",
  disclosed="2023-10",
  outcomes=[{"kind": "order", "text": "Japan’s privacy regulator issued corrective recommendations", "year": 2024}]),

 co("Tea", "teaonher.com", ["Tea app", "Tea Dating Advice"],
  title="2025 leak of user photos and IDs", date="2025-07", affected="About 72,000 images",
  categories=["Selfies and ID document photos (about 13,000)", "Images from posts, comments and messages"],
  description="In July 2025 people on 4chan found an exposed storage system of Tea, a US app where women share information about men they date. About 72,000 images leaked, including around 13,000 selfies and photo IDs used to verify accounts. Tea said only users who signed up before February 2024 were affected.",
  source_name="Engadget", source_url="https://www.engadget.com/cybersecurity/tea-app-suffers-breach-exposing-thousands-of-user-images-190731414.html",
  disclosed="2025-07"),

 co("Animal Jam", "animaljam.com", ["WildWorks"],
  title="2020 leak of a children’s game database", date="2020-10", affected="About 46 million records",
  categories=["Parent email addresses (about 7 million)", "Player usernames (about 32 million)", "Birth years (about 14.8 million)", "Hashed passwords"],
  description="In October 2020 attackers got a key to a server of WildWorks, maker of the children’s game Animal Jam, from a chat channel, and took its user database. WildWorks said no children’s full names were leaked and asked users to change their passwords.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2020/11/16/animal-jam-data-breach",
  disclosed="2020-11"),

 co("National Public Data", "nationalpublicdata.com", ["NPD", "Jerico Pictures"],
  title="Leak of a background-check database", date="2023-12", timing_unclear=True,
  affected="1.3 million people according to its notice; lawsuits claimed billions of records",
  categories=["Names", "Email addresses", "Home addresses", "Phone numbers", "Social Security numbers"],
  description="National Public Data, a US background-check company, confirmed in August 2024 that a hacker had leaked data including names, addresses and Social Security numbers, possibly from late 2023. It told regulators about 1.3 million people were affected, while lawsuits claimed far more. The company shut down in December 2024.",
  source_name="Engadget", source_url="https://www.engadget.com/cybersecurity/national-public-data-confirms-breach-that-exposed-americans-social-security-numbers-100046695.html",
  disclosed="2024-08"),

 co("SFR", "sfr.fr", ["RED by SFR"],
  title="2024 theft of order data", date="2024-09", affected="Tens of thousands of customers who recently ordered",
  categories=["Names", "Home addresses", "Bank account numbers (IBAN)"],
  description="In September 2024 the French mobile operator SFR found unauthorised access to a tool used to manage orders, exposing details of customers who had recently ordered a phone or plan, including their bank account numbers (IBAN). SFR reported it to France’s data protection authority.",
  source_name="Presse-citron", source_url="https://www.presse-citron.net/sfr-a-son-tour-victime-dune-cyberattaque-iban-numeros-de-carte-et-adresses-compromis/",
  disclosed="2024-09"),
]

have = {c["name"].lower() for c in d["companies"]}
for c in new:
    assert c["name"].lower() not in have, "already in the database: " + c["name"]
d["companies"] += new
d["updated"] = "2026-12-06"
DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("added %d companies, now %d" % (len(new), len(d["companies"])))
