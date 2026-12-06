"""Batch 14 (December 2026): health care, tech companies and household names. Records cite a regulator or the
company where possible, otherwise an established news outlet reporting the company's own confirmation.

Run from the repository root:  python3 tools/batches/2026-12-batch-14.py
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
 co("Rite Aid", "riteaid.com", [],
  title="2024 ransomware attack on a pharmacy chain", date="2024-06",
  affected="About 2.2 million people",
  categories=["Names", "Home addresses", "Dates of birth", "Driver’s licence or other ID numbers"],
  description="In June 2024 attackers posing as an employee got into Rite Aid’s systems and took data about people who bought or tried to buy certain retail products between 2017 and 2018. Rite Aid notified about 2.2 million people and offered a year of credit monitoring.",
  source_name="Malwarebytes", source_url="https://www.malwarebytes.com/pl/blog/news/2024/07/rite-aid-says-2-2-million-people-affected-in-data-breach",
  disclosed="2024-07"),

 co("Blue Shield of California", "blueshieldca.com", ["Blue Shield CA"],
  title="Member data sent to Google’s advertising tools", date="2021-04",
  affected="About 4.7 million members",
  categories=["Insurance plan details", "Names", "Medical claim service dates and providers", "Patient financial responsibility", "Search terms used to find doctors"],
  description="From April 2021 to January 2024 Blue Shield of California had Google Analytics set up in a way that shared member information from its websites with Google Ads, which Google may have used for targeted ads. Blue Shield found it in 2025 and notified about 4.7 million members. It said no Social Security, licence, bank or card numbers were shared.",
  source_name="Healthcare Dive", source_url="https://www.healthcaredive.com/news/blue-shield-california-data-breach-4-7-million-google/746280/",
  disclosed="2025-04"),

 co("Kaiser Permanente", "kaiserpermanente.org", ["Kaiser", "Kaiser Foundation Health Plan"],
  title="Patient data sent to Google, Microsoft and X through tracking code", date="2024", timing_unclear=True,
  affected="About 13.4 million members and patients",
  categories=["Names", "IP addresses", "Whether someone was signed in", "Pages visited and search terms in its health encyclopaedia"],
  description="In April 2024 Kaiser Permanente, a large US health system and insurer, told the US health department that tracking code on its websites and apps had sent information about how members used them to companies such as Google, Microsoft and X. It said no passwords, Social Security numbers, financial details or card numbers were included.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2024/04/25/kaiser-permanente-health-plan-millions-data-breach/",
  disclosed="2024-04"),

 co("Scripps Health", "scripps.org", ["Scripps"],
  title="2021 ransomware attack on a hospital system", date="2021-04",
  affected="147,267 patients reported to the US health department",
  categories=["Names", "Home addresses", "Dates of birth", "Health insurance information", "Medical record numbers and treatment information", "Social Security numbers and driver’s licence numbers (some people)"],
  description="In April 2021 a ransomware attack shut down systems at Scripps Health in San Diego for about a month, forcing staff back to paper records. Attackers also took patient data. In 2022 Scripps agreed to pay about $3.5 million to settle a class action, without admitting wrongdoing.",
  source_name="Becker’s Hospital Review", source_url="https://www.beckershospitalreview.com/cybersecurity/scripps-pays-3-5m-to-settle-data-breach-lawsuit.html",
  disclosed="2021-06",
  outcomes=[{"kind": "settlement", "text": "About $3.5 million class action settlement", "year": 2022}]),

 co("Episource", "episource.com", [],
  title="2025 cyber attack on a medical coding company", date="2025-01",
  affected="About 5.4 million people",
  categories=["Names", "Contact details", "Health insurance information", "Medical records, diagnoses and test results", "Social Security numbers and dates of birth (some people)"],
  description="Between 27 January and 6 February 2025 an attacker got into the systems of Episource, which handles medical coding for US health insurers and doctors, and copied patient data. Episource notified about 5.4 million people. One of its customers said it was a ransomware attack.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2025/07/14/episource-is-notifying-millions-of-people-that-their-health-data-was-stolen",
  disclosed="2025-06"),

 co("Globe Life", "globelife.com", ["Globe Life Inc", "American Income Life"],
  title="2024 extortion attempt after data theft at insurance agencies", date="2024-06",
  affected="About 850,000 people notified, plus earlier notices",
  categories=["Names", "Contact details", "Social Security numbers", "Health information", "Insurance policy information"],
  description="In 2024 Globe Life, a US life insurer, found that hackers had got into databases kept by a few independent insurance agency owners. They then tried to extort the company. Globe Life refused to pay, told the FBI and offered credit monitoring to about 850,000 more people whose data was in those databases.",
  source_name="Globe Life filing (US Securities and Exchange Commission)",
  source_url="https://www.sec.gov/Archives/edgar/data/320335/000032033524000056/gl-20241017.htm",
  disclosed="2024-06"),

 co("Arnold Clark", "arnoldclark.com", [],
  title="2022 ransomware attack on a car dealer", date="2022-12",
  affected="Some customers; no total given",
  categories=["Names", "Home addresses", "Dates of birth", "Passport and driver’s licence details", "Bank account details", "National Insurance numbers"],
  description="On 23 December 2022 a ransomware attack forced Arnold Clark, the UK’s largest car dealer, to take its systems offline. It first believed customer data was safe, but later wrote to customers to say their personal data had been stolen. The Play ransomware group claimed the attack.",
  source_name="Computer Weekly", source_url="https://www.computerweekly.com/news/365530199/Arnold-Clark-customer-data-was-stolen-in-Play-ransomware-attack",
  disclosed="2023-01"),

 co("Boots", "boots.com", ["Boots Advantage Card", "Walgreens Boots Alliance"],
  title="2020 takeover of loyalty accounts with reused passwords", date="2020-03",
  affected="About 150,000 accounts",
  categories=["Account logins (email addresses and passwords reused from other breaches)", "Loyalty points account balances"],
  description="In March 2020 criminals used email addresses and passwords stolen from other sites to log in to about 150,000 Boots Advantage Card accounts. Boots temporarily stopped people paying with points, said its own systems were not breached and restored stolen points.",
  source_name="ITPro", source_url="https://www.itpro.com/policy-legislation/data-protection/354922/150000-boots-advantage-card-accounts-affected-by-password",
  disclosed="2020-03"),

 co("MediSecure", "medisecure.com.au", [],
  title="2024 ransomware attack on an electronic prescription service", date="2024-04",
  affected="About 12.9 million people in Australia",
  categories=["Names", "Home addresses", "Dates of birth", "Phone numbers", "Medicare card numbers", "Prescription and medication health information"],
  description="In April 2024 attackers encrypted a database server at MediSecure, which had handled electronic prescriptions in Australia, and stole data on about 12.9 million people who used it between 2019 and 2023, the largest number ever reported to Australia’s privacy regulator. MediSecure went into administration weeks later.",
  source_name="Office of the Australian Information Commissioner", source_url="https://www.oaic.gov.au/news/media-centre/statement-on-medisecure-breach",
  disclosed="2024-05"),

 co("Pizza Hut Australia", "pizzahut.com.au", ["Pizza Hut"],
  title="2023 theft of customer data", date="2023-09", timing_unclear=True,
  affected="About 193,000 customers",
  categories=["Names", "Delivery addresses", "Email addresses", "Phone numbers", "Order details", "Passwords (encrypted)", "Payment card numbers (encrypted)"],
  description="In September 2023 Pizza Hut Australia said someone had got into its customer data, including delivery details and, for registered customers, encrypted passwords and card numbers. It notified about 193,000 customers and said only a small part of them had their information taken.",
  source_name="IAPP", source_url="https://iapp.org/news/a/pizza-hut-australia-customers-affected-by-data-breach",
  disclosed="2023-09"),

 co("Grab", "grab.com", ["GrabCar", "GrabHitch", "Grab Holdings"],
  title="App update exposed ride-sharing users’ details", date="2019-08",
  affected="21,541 users in Singapore",
  categories=["Names", "Profile photos", "Vehicle and trip details"],
  description="In August 2019 a change to Grab’s app let some users see personal details of more than 21,000 GrabHitch drivers and passengers. Singapore’s privacy regulator found Grab didn’t manage changes to its systems carefully enough and fined it S$10,000 in 2020, its fourth data protection breach in Singapore since 2018.",
  source_name="Personal Data Protection Commission (Singapore)", source_url="https://www.pdpc.gov.sg/all-commissions-decisions/2020/09/breach-of-the-protection-obligation-by-grabcar",
  outcomes=[{"kind": "fine", "text": "S$10,000 fine and an order to adopt data protection by design", "year": 2020}]),

 co("Reddit", "reddit.com", [],
  title="2023 phishing attack on an employee", date="2023-02",
  affected="Some employees, former employees and advertisers; Reddit gave no total",
  categories=["Internal documents and source code", "Employee contact details", "Limited advertiser information"],
  description="On 5 February 2023 an attacker used a fake login page to steal a Reddit employee’s password and two-factor code, and got into internal documents, code and business systems. The employee reported it straight away. Reddit said there was no sign that users’ private data or passwords were accessed.",
  source_name="Malwarebytes", source_url="https://www.malwarebytes.com/blog/news/2023/02/reddit-systems-compromised-by-phish-attack-heres-what-you-need-to-do-next",
  disclosed="2023-02"),

 co("Peloton", "onepeloton.com", [],
  title="2021 flaw let anyone read riders’ private profile data", date="2021-01",
  affected="Peloton gave no total",
  categories=["User IDs", "Age and gender", "Weight", "Location (city)", "Workout statistics"],
  description="In January 2021 a researcher told Peloton that its systems let anyone, even people without an account, pull private profile data of its riders, including users whose profiles were set to private. Peloton fixed it fully only after a journalist asked about it in May 2021. It didn’t say whether anyone had misused the flaw.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2021/05/05/peloton-bug-account-data-leak/",
  disclosed="2021-05"),

 co("Dave", "dave.com", ["Dave Inc", "Dave.com"],
  title="2020 theft of banking app users’ data through a supplier", date="2020-06", timing_unclear=True,
  affected="7.5 million users (about 3 million unique email addresses)",
  categories=["Names", "Email addresses", "Dates of birth", "Phone numbers", "Home addresses", "Passwords (hashed)", "Social Security numbers (encrypted)"],
  description="In July 2020 the US banking app Dave confirmed that hackers had stolen user data through Waydev, an analytics company it had worked with, after the data was published on a hacker forum. Dave reset passwords and said it had seen no unauthorised account activity.",
  source_name="Dark Reading", source_url="https://www.darkreading.com/attacks-breaches/7-5m-banking-customers-affected-in-dave-security-breach",
  disclosed="2020-07"),

 co("Mint Mobile", "mintmobile.com", [],
  title="2023 theft of mobile customer data", date="2023-12", timing_unclear=True,
  affected="Mint Mobile gave no total",
  categories=["Names", "Phone numbers", "Email addresses", "SIM card serial numbers and IMEI numbers", "Service plan details"],
  description="In December 2023 Mint Mobile, a US mobile provider, told customers that someone had obtained some of their information, including SIM card and phone identifiers, which can help criminals take over phone numbers. It said no payment details or passwords were taken.",
  source_name="Security Affairs", source_url="https://securityaffairs.com/156295/data-breach/mint-mobile-data-breach-2.html",
  disclosed="2023-12"),

 co("Norton LifeLock", "norton.com", ["Norton", "NortonLifeLock", "Gen Digital", "Norton Password Manager"],
  title="2022 takeover of accounts with reused passwords", date="2022-12",
  affected="About 925,000 accounts targeted, including about 8,000 Password Manager users",
  categories=["Account logins (email addresses and passwords reused from other breaches)", "Names", "Phone numbers", "Mailing addresses", "Passwords saved in Norton Password Manager (where the vault used the same password)"],
  description="In December 2022 criminals used email addresses and passwords stolen elsewhere to try to log in to about 925,000 Norton accounts, and succeeded with some. Norton warned that saved passwords in its Password Manager could have been exposed when people used the same password for the vault, and reset the affected accounts.",
  source_name="The Record", source_url="https://therecord.media/norton-lifelock-says-925000-accounts-targeted-by-credential-stuffing-attacks",
  disclosed="2023-01"),

 co("Colonial Pipeline", "colpipe.com", [],
  title="2021 ransomware attack that shut a fuel pipeline", date="2021-05",
  affected="5,810 people, mostly current and former employees and their families",
  categories=["Names", "Contact details", "Dates of birth", "Social Security numbers", "Driver’s licence and military ID numbers", "Health insurance information"],
  description="In May 2021 the DarkSide ransomware gang hit Colonial Pipeline, which shut down the largest fuel pipeline in the US for days and caused fuel shortages on the East Coast. The company paid a ransom, part of which the FBI later recovered. Attackers also took personal records of 5,810 people.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/colonial-pipeline-confirms-personal-information-impacted-ransomware-attack",
  disclosed="2021-08"),

 co("DISH Network", "dish.com", ["DISH", "EchoStar", "Boost Mobile", "Sling TV"],
  title="2023 ransomware attack on a TV and mobile provider", date="2023-02",
  affected="About 297,000 people, mostly current and former employees and their families",
  categories=["Employee records", "Names", "Social Security numbers", "Driver’s licence numbers"],
  description="In February 2023 a ransomware attack knocked out DISH Network’s internal systems, websites and call centres for days. DISH told regulators that data had been taken; it later said this was employee-related records of current and former staff and their families, and that no customer data was involved.",
  source_name="DISH Network filing (US Securities and Exchange Commission)",
  source_url="https://www.sec.gov/Archives/edgar/data/1042642/000155837023002254/dish-20230223x8k.htm",
  disclosed="2023-02"),

 co("Riot Games", "riotgames.com", ["League of Legends", "Valorant"],
  title="2023 theft of game source code", date="2023-01",
  affected="No player data, Riot said",
  categories=["Game source code (League of Legends, Teamfight Tactics)"],
  description="In January 2023 attackers tricked their way into Riot Games’ development environment and took source code for League of Legends, Teamfight Tactics and an old anti-cheat system, then demanded $10 million. Riot refused to pay and said no player data or personal information was taken.",
  source_name="Axios", source_url="https://www.axios.com/2023/01/24/riot-games-league-of-legends-source-code-cyberattack",
  disclosed="2023-01"),

 co("CD Projekt", "cdprojekt.com", ["CD Projekt Red", "CDPR", "GOG"],
  title="2021 ransomware attack on a game developer", date="2021-02",
  affected="Possibly current and former employees and contractors; the company found no proof their data left its network",
  categories=["Game source code", "Internal company documents", "Employee and contractor details (possibly)"],
  description="In February 2021 attackers got into the network of CD Projekt, maker of The Witcher and Cyberpunk 2077, stole data and left a ransom note. The company refused to pay. Stolen source code was later spread online. It warned staff their details might have been taken, but later said it found no evidence personal data had left its network.",
  source_name="CD Projekt", source_url="https://www.cdprojekt.com/en/media/news/information-regarding-data-security/",
  statement={"title": "Information regarding data security", "url": "https://www.cdprojekt.com/en/media/news/information-regarding-data-security/"},
  disclosed="2021-02"),

 co("Cisco", "cisco.com", ["Cisco Systems"],
  title="2022 break-in using an employee’s saved password", date="2022-05",
  affected="No customer data, Cisco said",
  categories=["Files from an employee’s cloud storage folder"],
  description="In May 2022 an attacker took over a Cisco employee’s personal Google account, where work passwords were saved, and tricked the employee into approving two-factor prompts. The attacker got into Cisco’s network and took files from one employee’s Box folder. Cisco disclosed it in August 2022 after the Yanluowang ransomware group posted file names.",
  source_name="The Register", source_url="https://www.theregister.com/2022/08/11/cisco_corporate_network_compromised/",
  disclosed="2022-08"),

 co("Nvidia", "nvidia.com", ["NVIDIA Corporation"],
  title="2022 Lapsus$ hack", date="2022-02",
  affected="Employees; Nvidia gave no total",
  categories=["Employee login credentials", "Proprietary company information and source code"],
  description="In February 2022 the Lapsus$ hacking group broke into Nvidia, took about a terabyte of data and leaked some of it, including employee login details and chip design and driver information. Nvidia confirmed employee credentials and proprietary information were taken and said it didn’t expect disruption to its business.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2022/03/01/nvidia-hackers-leak-ransomware",
  disclosed="2022-03"),

 co("Hewlett Packard Enterprise", "hpe.com", ["HPE", "Hewlett Packard"],
  title="Russian state hackers read staff emails", date="2023-05",
  affected="A small share of staff mailboxes; some people were later notified their data was in them",
  categories=["Staff emails and attachments", "Social Security numbers and payment card numbers found in emails (some people)"],
  description="Hackers believed to be Midnight Blizzard, linked to Russian intelligence, got into Hewlett Packard Enterprise’s cloud email from May 2023 and took data from mailboxes of some staff, including its cybersecurity team. HPE learned of it in December 2023 and told regulators in January 2024; in 2025 it notified people whose personal data was in the emails.",
  source_name="Hewlett Packard Enterprise filing (US Securities and Exchange Commission)",
  source_url="https://www.sec.gov/Archives/edgar/data/1645590/000164559024000009/hpe-20240119.htm",
  disclosed="2024-01"),

 co("Boeing", "boeing.com", ["The Boeing Company", "Boeing Global Services"],
  title="2023 LockBit ransomware attack", date="2023-10",
  affected="Boeing gave no total",
  categories=["Internal company data and system backups"],
  description="In October 2023 the LockBit ransomware group hit parts of Boeing’s parts and distribution business. Boeing refused a $200 million ransom demand, and in November LockBit published about 43GB of stolen data, mostly system backups. Boeing said flight safety was not affected.",
  source_name="TechRadar", source_url="https://www.techradar.com/pro/security/boeing-says-it-refused-to-pay-massive-ransomware-demand",
  disclosed="2023-11"),
]

have = {c["name"].lower() for c in d["companies"]}
for c in new:
    assert c["name"].lower() not in have, "already in the database: " + c["name"]
d["companies"] += new
d["updated"] = "2026-12-06"
DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("added %d companies, now %d" % (len(new), len(d["companies"])))
