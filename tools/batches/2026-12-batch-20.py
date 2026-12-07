"""Batch 20 (December 2026): banks and payments, UK companies, industry, energy and logistics. Records cite a regulator, court or the
company where possible, otherwise an established news outlet reporting the company's own confirmation.

Run from the repository root:  python3 tools/batches/2026-12-batch-20.py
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
 co("Citigroup", "citigroup.com", ["Citi", "Citibank"],
  title="2011 theft of credit card account data", date="2011-05",
  affected="About 360,000 card accounts in North America",
  categories=["Names", "Payment card account numbers", "Email addresses", "Contact details"],
  description="In June 2011 Citigroup said hackers had got into its online card account site in May and viewed data on about 360,000 North American card accounts, by changing account numbers in the web address once logged in. It said birth dates, Social Security numbers and security codes were not exposed, and reissued cards.",
  source_name="Reuters", source_url="https://www.reuters.com/article/us-citigroup-hacking-idUSTRE7584TQ20110609",
  disclosed="2011-06"),

 co("TD Ameritrade", "tdameritrade.com", ["Ameritrade", "Charles Schwab"],
  title="2007 theft of client contact data", date="2007-09", timing_unclear=True,
  affected="About 6.3 million clients",
  categories=["Names", "Home addresses", "Email addresses", "Phone numbers"],
  description="In September 2007 TD Ameritrade said someone had planted code in its systems and taken contact details of about 6.3 million clients, which spammers used to send stock tips. It said account numbers, passwords and Social Security numbers were held elsewhere and not taken.",
  source_name="The New York Times", source_url="https://www.nytimes.com/2007/09/15/business/15broker.html",
  disclosed="2007-09"),

 co("MoneyGram", "moneygram.com", [],
  title="2024 cyberattack on a money transfer company", date="2024-09",
  affected="MoneyGram gave no total",
  categories=["Names", "Home addresses", "Phone numbers", "Social Security numbers", "Government ID documents", "Bank account numbers", "Transaction details"],
  description="On 20 September 2024 attackers tricked MoneyGram’s IT help desk into giving them access, then took customer data, and the money transfer service was down worldwide for about five days. MoneyGram said it had no sign customer funds were taken.",
  source_name="MoneyGram", source_url="https://www.moneygram.com/mgo/us/en/m/cyber-incident/",
  statement={"title": "Cybersecurity incident update", "url": "https://www.moneygram.com/mgo/us/en/m/cyber-incident/"},
  disclosed="2024-09"),

 co("Prosper", "prosper.com", ["Prosper Marketplace"],
  title="2025 theft of customer and loan applicant data", date="2025-09",
  affected="About 17.6 million email addresses, according to Have I Been Pwned",
  categories=["Names", "Social Security numbers", "Dates of birth", "Home addresses", "Income and employment details"],
  description="In September 2025 Prosper, a US personal loan platform, said someone had got unauthorised access to its systems and taken customer and loan applicant data, including Social Security numbers. It said customer accounts and funds were not accessed.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/prosper-data-breach-impacts-17-6-million-accounts/",
  disclosed="2025-09"),

 co("CardSystems Solutions", "cardsystems.com", ["CardSystems"],
  title="2004 to 2005 theft of card data from a payment processor", date="2004-09",
  affected="Tens of millions of cards; about 40 million exposed",
  categories=["Payment card numbers", "Card expiry dates", "Card security codes"],
  description="The US Federal Trade Commission found that CardSystems, which processed card payments for small businesses, stored card data it should not have kept and failed to protect it, letting hackers take data on tens of millions of cards. It was one of the largest card breaches of its time.",
  source_name="US Federal Trade Commission", source_url="https://www.ftc.gov/news-events/news/press-releases/2006/02/cardsystems-solutions-settles-ftc-charges",
  disclosed="2005-06",
  outcomes=[{"kind": "order", "text": "The FTC ordered CardSystems to run a security program with outside audits for 20 years.", "year": 2006}]),

 co("Dave & Buster’s", "daveandbusters.com", ["Dave and Busters", "Dave & Buster's"],
  title="2007 to 2008 card theft at restaurant tills", date="2007-04",
  affected="About 130,000 payment cards",
  categories=["Payment card numbers", "Card expiry dates"],
  description="The US Federal Trade Commission found that Dave & Buster’s, the restaurant and arcade chain, failed to watch its network for intruders, letting hackers install software that captured card data from 2007 to 2008, about 130,000 cards in all.",
  source_name="US Federal Trade Commission", source_url="https://www.ftc.gov/news-events/news/press-releases/2010/03/dave-busters-settles-ftc-charges-it-failed-protect-consumers-information",
  disclosed="2008-05",
  outcomes=[{"kind": "order", "text": "The FTC ordered Dave & Buster’s to run a security program with outside audits for 10 years.", "year": 2010}]),

 co("Tesco Bank", "tescobank.com", ["Tesco"],
  title="2016 theft from customer current accounts", date="2016-11",
  affected="8,261 customers lost £2.26 million",
  categories=["Debit card numbers", "Bank account balances"],
  description="Over a weekend in November 2016 criminals used weaknesses in Tesco Bank’s debit card systems to make thousands of fake transactions and took £2.26 million from 8,261 customer accounts. Tesco Bank refunded everyone. The UK financial regulator said it was a largely avoidable attack.",
  source_name="UK Financial Conduct Authority", source_url="https://www.fca.org.uk/news/press-releases/fca-fines-tesco-bank-failures-2016-cyber-attack",
  disclosed="2016-11",
  outcomes=[{"kind": "fine", "text": "The Financial Conduct Authority fined Tesco Bank £16.4 million.", "year": 2018}]),

 co("Travelex", "travelex.com", [],
  title="2020 Sodinokibi ransomware attack", date="2019-12",
  affected="Travelex gave no total",
  categories=["Service outage", "Some customer data"],
  description="On New Year’s Eve 2019 the Sodinokibi ransomware gang encrypted Travelex’s systems, taking its foreign exchange website and services at banks and airports offline for weeks. Travelex reportedly paid a $2.3 million ransom. It said it had no evidence customer data was taken.",
  source_name="BBC News", source_url="https://www.bbc.co.uk/news/business-51017852",
  disclosed="2020-01"),

 co("Royal Mail", "royalmail.com", ["Royal Mail Group", "International Distribution Services"],
  title="2023 LockBit ransomware attack", date="2023-01",
  affected="Royal Mail gave no total",
  categories=["Service outage", "Some employee and customer data"],
  description="In January 2023 LockBit ransomware hit Royal Mail’s international shipping systems, stopping it from sending letters and parcels abroad for about six weeks. Royal Mail refused the gang’s £66 million ransom demand.",
  source_name="BBC News", source_url="https://www.bbc.co.uk/news/business-64244121",
  disclosed="2023-01"),

 co("Southern Water", "southernwater.co.uk", [],
  title="2024 Black Basta ransomware attack", date="2024-01",
  affected="About 470,000 customers and some employees",
  categories=["Names", "Home addresses", "Dates of birth", "Bank account details", "ID document scans (some)"],
  description="In January 2024 the Black Basta ransomware gang got into Southern Water’s systems and published some of the data it took. The English water company said it would write to about 5% to 10% of its customers whose personal data was affected, as well as current and former staff.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2024/02/14/uk-utility-giant-southern-water-says-hackers-stole-personal-data-of-hundreds-of-thousands-of-customers/",
  disclosed="2024-01"),

 co("Bupa", "bupa.com", ["Bupa Global"],
  title="2017 theft of customer data by an employee", date="2017-01",
  affected="547,000 customers",
  categories=["Names", "Dates of birth", "Email addresses", "Nationality", "Health insurance policy details"],
  description="In 2017 a Bupa employee used a customer system to copy data on 547,000 international health insurance customers, which was then offered for sale online. The UK data protection regulator found Bupa had not watched for unusual activity on the system for months.",
  source_name="The Register", source_url="https://www.theregister.com/2018/09/28/bupa_fine_dark_web/",
  disclosed="2017-07",
  outcomes=[{"kind": "fine", "text": "The Information Commissioner’s Office fined Bupa £175,000.", "year": 2018}]),

 co("Kido International", "kidoschools.com", ["Kido Nurseries", "Kido"],
  title="2025 theft of nursery children’s data", date="2025-09",
  affected="About 8,000 children, and parents and staff",
  categories=["Children’s names", "Photos", "Home addresses", "Parents’ contact details", "Some health and safeguarding notes"],
  description="In September 2025 a ransomware group calling itself Radiant stole data from Kido, a chain of nurseries in London, through a childcare software supplier, and posted children’s profiles to pressure the company. After public outcry it took them down and said it had deleted the data. Police arrested two teenagers.",
  source_name="ITPro", source_url="https://www.itpro.com/security/teens-arrested-over-nursery-chain-kido-hack",
  disclosed="2025-09"),

 co("Norsk Hydro", "hydro.com", ["Hydro"],
  title="2019 LockerGoga ransomware attack", date="2019-03",
  affected="About 22,000 company computers; no customer data reported",
  categories=["Service outage"],
  description="On 19 March 2019 LockerGoga ransomware hit Norsk Hydro, one of the world’s largest aluminium makers, forcing it to switch plants to manual operation. Hydro refused to pay, was open about the attack throughout, and put the cost at about NOK 800 million.",
  source_name="Norsk Hydro", source_url="https://www.hydro.com/en/global/media/on-the-agenda/cyber-attack/",
  statement={"title": "Cyber-attack on Hydro", "url": "https://www.hydro.com/en/global/media/on-the-agenda/cyber-attack/"},
  disclosed="2019-03"),

 co("JBS", "jbs.com.br", ["JBS USA", "JBS Foods", "Pilgrim's Pride"],
  title="2021 REvil ransomware attack on a meat producer", date="2021-05",
  affected="No customer, supplier or employee data, JBS said",
  categories=["Service outage"],
  description="On 30 May 2021 REvil ransomware hit JBS, the world’s largest meat company, shutting its beef plants in the US, Canada and Australia for days. JBS paid an $11 million ransom in bitcoin to avoid further disruption and said no customer, supplier or employee data was compromised.",
  source_name="NPR", source_url="https://www.npr.org/2021/06/09/1004964822/jbs-paid-an-11-million-ransom-to-cyberattackers",
  disclosed="2021-05"),

 co("Maersk", "maersk.com", ["A.P. Moller-Maersk", "A.P. Møller-Mærsk"],
  title="2017 NotPetya malware attack", date="2017-06",
  affected="No customer data reported",
  categories=["Service outage"],
  description="On 27 June 2017 the NotPetya malware, spread through Ukrainian accounting software, wiped tens of thousands of Maersk’s computers, halting the shipping giant’s port terminals and booking systems around the world. Maersk rebuilt its network in about ten days and put the cost at up to $300 million.",
  source_name="Wired", source_url="https://www.wired.com/story/notpetya-cyberattack-ukraine-russia-code-crashed-the-world/",
  disclosed="2017-06"),

 co("Merck", "merck.com", ["Merck & Co.", "MSD"],
  title="2017 NotPetya malware attack", date="2017-06",
  affected="No patient data reported",
  categories=["Service outage"],
  description="On 27 June 2017 NotPetya malware wiped about 40,000 of Merck’s computers, disrupting drug manufacturing and research, and the company estimated its losses at about $1.4 billion. Its insurers refused to pay, calling NotPetya an act of war.",
  source_name="Reuters", source_url="https://www.reuters.com/legal/litigation/merck-insurers-settle-litigation-over-14-bln-notpetya-cyberattack-claim-2024-01-04/",
  disclosed="2017-06",
  outcomes=[{"kind": "court", "text": "New Jersey courts ruled the insurers’ war exclusion did not apply, and Merck later settled with them.", "year": 2023}]),

 co("Clorox", "thecloroxcompany.com", ["The Clorox Company"],
  title="2023 cyberattack on a consumer goods maker", date="2023-08",
  affected="No customer data reported",
  categories=["Service outage", "Some employee data"],
  description="In August 2023 attackers got into Clorox’s network by tricking its IT help desk, an outside supplier, into resetting passwords. Orders and production were disrupted for weeks, leaving its products short on shelves, and Clorox put the cost at about $49 million.",
  source_name="Reuters", source_url="https://www.reuters.com/legal/clorox-sues-cognizant-over-380-million-cyberattack-2025-07-22/",
  disclosed="2023-08",
  outcomes=[{"kind": "court", "text": "Clorox sued Cognizant, its IT help desk supplier, for $380 million over the attack.", "year": 2025}]),

 co("Halliburton", "halliburton.com", [],
  title="2024 RansomHub attack on an oilfield services company", date="2024-08",
  affected="Halliburton gave no total",
  categories=["Company data", "Service outage"],
  description="In August 2024 ransomware attackers got into Halliburton’s systems and took data, forcing it to shut some systems down. Halliburton, one of the largest oilfield services companies, said it cost about $35 million. The RansomHub gang was linked to the attack.",
  source_name="Reuters", source_url="https://www.reuters.com/technology/cybersecurity/halliburton-says-unauthorized-third-party-accessed-exfiltrated-information-2024-08-30/",
  disclosed="2024-08"),

 co("American Water Works", "amwater.com", ["American Water"],
  title="2024 cyberattack on the largest US water utility", date="2024-10",
  affected="American Water gave no total",
  categories=["Customer portal and billing outage"],
  description="In October 2024 American Water, the largest regulated water utility in the US, found unauthorised activity in its systems and shut down its customer portal and billing, pausing bills for about two weeks. It said water treatment and supply were not affected.",
  source_name="Reuters", source_url="https://www.reuters.com/technology/cybersecurity/american-water-works-says-it-was-hit-by-cybersecurity-incident-2024-10-07/",
  disclosed="2024-10"),

 co("Johnson Controls", "johnsoncontrols.com", ["JCI"],
  title="2023 Dark Angels ransomware attack", date="2023-09",
  affected="Johnson Controls gave no total",
  categories=["Company data", "Service outage"],
  description="In September 2023 ransomware hit Johnson Controls, a maker of building security and air conditioning systems, which said attackers had taken data from its systems. The Dark Angels gang demanded $51 million, and the attack cost the company about $27 million.",
  source_name="BleepingComputer", source_url="https://www.bleepingcomputer.com/news/security/johnson-controls-says-ransomware-attack-cost-27-million-data-stolen/",
  disclosed="2023-09"),

 co("FedEx", "fedex.com", ["Bongo International"],
  title="2018 scanned ID documents left in open cloud storage", date="2018-02", timing_unclear=True,
  affected="About 119,000 scanned documents",
  categories=["Passport scans", "Driver’s licenses", "Names", "Home addresses", "Phone numbers"],
  description="In February 2018 researchers found that Bongo International, a shipping company FedEx bought in 2014, had left more than 119,000 scanned customer IDs, such as passports and driver’s licenses, in online storage anyone could open. FedEx confirmed it and secured the data.",
  source_name="ZDNet", source_url="https://www.zdnet.com/article/unsecured-server-exposes-fedex-customer-records/",
  disclosed="2018-02"),

 co("DP World Australia", "dpworld.com", ["DP World"],
  title="2023 cyberattack on ports", date="2023-11",
  affected="Current and former employees",
  categories=["Employee personal information", "Port operations outage"],
  description="On 10 November 2023 a cyberattack forced DP World Australia, which handles about 40% of Australia’s sea freight, to cut its ports off from the internet for three days, stranding tens of thousands of containers. It later said attackers had taken some employee data.",
  source_name="DP World", source_url="https://www.dpworld.com/australia/contact-us/cybersecurity-incident",
  disclosed="2023-11"),

 co("Honda", "honda.com", ["Honda Motor"],
  title="2020 ransomware attack on car plants", date="2020-06",
  affected="No customer data reported",
  categories=["Service outage"],
  description="In June 2020 ransomware hit Honda’s internal network, halting some car and motorcycle factories in the US, Japan, Brazil and India and disrupting its customer service. Honda said there was no evidence that customer data was lost.",
  source_name="BBC News", source_url="https://www.bbc.co.uk/news/technology-52982427",
  disclosed="2020-06"),

 co("Mitsubishi Electric", "mitsubishielectric.com", [],
  title="2019 hack of the company network", date="2019-06",
  affected="About 8,000 people, mostly job applicants and employees",
  categories=["Names", "Employment details", "Defence and infrastructure documents"],
  description="In January 2020 Mitsubishi Electric said hackers, reported to be a Chinese group, had got into its network in 2019 and may have taken personal data of about 8,000 people and some confidential business and government documents.",
  source_name="The Japan Times", source_url="https://www.japantimes.co.jp/news/2020/01/20/business/corporate-business/mitsubishi-electric-hit-cyberattack/",
  disclosed="2020-01"),

 co("Olympus", "olympus-global.com", ["Olympus Corporation"],
  title="2021 BlackMatter ransomware attack", date="2021-09",
  affected="Olympus gave no total",
  categories=["Service outage"],
  description="In September 2021 BlackMatter ransomware hit Olympus’s systems in Europe, the Middle East and Africa, and a second attack in October hit its systems in the Americas. The Japanese camera and medical equipment maker took systems offline to contain them.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2021/09/12/technology-giant-olympus-hit-by-blackmatter-ransomware/",
  disclosed="2021-09"),

 co("Foxconn", "foxconn.com", ["Hon Hai Precision Industry"],
  title="2020 DoppelPaymer ransomware attack", date="2020-11",
  affected="Foxconn gave no total",
  categories=["Company files", "Service outage"],
  description="Over Thanksgiving weekend 2020 the DoppelPaymer ransomware gang hit a Foxconn factory in Mexico, encrypting about 1,200 servers, stealing files and demanding about $34 million. Foxconn, which assembles iPhones, confirmed the attack. It was hit again in 2022 and 2024.",
  source_name="BleepingComputer", source_url="https://www.bleepingcomputer.com/news/security/foxconn-electronics-giant-hit-by-ransomware-34-million-ransom/",
  disclosed="2020-12"),

 co("Lockheed Martin", "lockheedmartin.com", [],
  title="2011 attack using stolen RSA security tokens", date="2011-05",
  affected="No customer or programme data, Lockheed said",
  categories=["Login security token data"],
  description="In May 2011 attackers used information stolen from RSA about its SecurID login tokens to try to break into the network of Lockheed Martin, the biggest US defence contractor. Lockheed said it spotted and stopped the attack and that no customer, programme or employee data was compromised.",
  source_name="Reuters", source_url="https://www.reuters.com/article/us-lockheed-network-idUSTRE74S1GL20110529",
  disclosed="2011-05"),

 co("Sopra Steria", "soprasteria.com", [],
  title="2020 Ryuk ransomware attack", date="2020-10",
  affected="No customer data reported",
  categories=["Service outage"],
  description="In October 2020 Ryuk ransomware hit Sopra Steria, a large French IT services company that works for European governments and banks. It said it contained the attack within hours, found no leaks of customer data, and put the cost at up to €50 million.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/financial-impact-ransomware-attack-sopra-steria-could-reach-50-million/",
  disclosed="2020-10"),

 co("Indigo Books & Music", "indigo.ca", ["Indigo", "Chapters"],
  title="2023 LockBit ransomware attack", date="2023-02",
  affected="Current and former employees; no customer data, Indigo said",
  categories=["Names", "Employee records", "Home addresses", "Bank account details", "Employee contact details"],
  description="On 8 February 2023 LockBit ransomware took down Indigo’s website and in-store card payments in Canada for weeks. Indigo, Canada’s biggest bookseller, refused to pay, said customer data was not affected and told current and former employees their personal data had been taken.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/canadian-bookstore-chain-indigo-says-employee-data-stolen-in-ransomware-attack/",
  disclosed="2023-02"),

 co("Suncor Energy", "suncor.com", ["Suncor", "Petro-Canada"],
  title="2023 cyberattack on an oil company", date="2023-06",
  affected="Suncor gave no total",
  categories=["Service outage", "Some customer and employee data"],
  description="In June 2023 a cyberattack on Suncor Energy, Canada’s second-largest oil company, knocked out card and app payments and Petro-Points rewards at its Petro-Canada gas stations for days. Suncor said some data was taken, and Petro-Canada told some Petro-Points members their contact details may have been affected.",
  source_name="Global News", source_url="https://globalnews.ca/news/9815865/suncor-cyberattack-petro-points/",
  disclosed="2023-06"),
]
have = {c["name"].lower() for c in d["companies"]}
for c in new:
    assert c["name"].lower() not in have, "already in the database: " + c["name"]
d["companies"] += new
d["updated"] = "2026-12-07"
DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("added %d companies, now %d" % (len(new), len(d["companies"])))
