"""Batch 21 (December 2026): companies in Asia, Europe, Canada, Australia and Latin America, taking the database to 500. Records cite a
regulator, court or the company where possible, otherwise an established news outlet reporting the company's own confirmation.

Run from the repository root:  python3 tools/batches/2026-12-batch-21.py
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
 co("SingHealth", "singhealth.com.sg", ["Singapore Health Services", "IHiS"],
  title="2018 theft of patient records", date="2018-06",
  affected="About 1.5 million patients, including the Prime Minister",
  categories=["Names", "NRIC ID numbers", "Home addresses", "Dates of birth", "Gender and ethnicity", "Outpatient medication and health records (about 160,000 patients)"],
  description="Between June and July 2018 state-linked hackers got into SingHealth, Singapore’s largest public health group, and took personal data of about 1.5 million patients and the medication records of about 160,000, including Prime Minister Lee Hsien Loong. A public inquiry found staff failings and weak security.",
  source_name="Personal Data Protection Commission Singapore", source_url="https://www.pdpc.gov.sg/-/media/Files/PDPC/PDF-Files/Press-Room/2019/Media-Release---SingHealth-and-IHIS_15-Jan-2019.pdf",
  disclosed="2018-07",
  outcomes=[{"kind": "fine", "text": "Singapore’s data protection regulator fined SingHealth S$250,000 and its IT provider IHiS S$750,000.", "year": 2019}]),

 co("RedMart", "redmart.lazada.sg", ["Lazada", "Lazada RedMart"],
  title="2020 theft of grocery shopper accounts", date="2020-10",
  affected="About 1.1 million accounts",
  categories=["Names", "Phone numbers", "Email addresses", "Home addresses", "Passwords (hashed)", "Partial card numbers"],
  description="In October 2020 Lazada said data on about 1.1 million accounts of RedMart, its Singapore grocery service, had been taken from a database run by an outside supplier and offered for sale. The database had not been updated in 18 months. Lazada logged out affected users.",
  source_name="The Straits Times", source_url="https://www.straitstimes.com/tech/tech-news/personal-data-of-11-million-lazada-redmart-accounts-stolen-in-security-breach",
  disclosed="2020-10"),

 co("ShopBack", "shopback.com", [],
  title="2020 theft of cashback app data", date="2020-09",
  affected="ShopBack gave no total",
  categories=["Names", "Email addresses", "Phone numbers", "Home addresses", "Partial card numbers", "Bank account numbers"],
  description="In September 2020 ShopBack, a Singapore cashback shopping app, said someone had got unauthorised access to a system holding customer data. It said full card numbers were not held and logged users out.",
  source_name="The Straits Times", source_url="https://www.straitstimes.com/tech/tech-news/shopback-hit-by-data-breach-says-no-card-details-compromised",
  disclosed="2020-09"),

 co("Razer", "razer.com", [],
  title="2020 shop order database left open online", date="2020-08",
  affected="About 100,000 customers",
  categories=["Names", "Email addresses", "Phone numbers", "Order details", "Billing and shipping addresses"],
  description="In September 2020 a researcher found that a database with order details of about 100,000 Razer online shop customers had been left open on the internet for weeks. Razer, the gaming hardware maker, thanked the researcher and secured it, saying no card or password data was exposed.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/razer-customer-data-exposed-server-misconfiguration/",
  disclosed="2020-09"),

 co("Hong Kong Broadband Network", "hkbn.net", ["HKBN"],
  title="2018 theft of an old customer database", date="2018-04",
  affected="About 380,000 customers and applicants",
  categories=["Names", "Home addresses", "Email addresses", "Phone numbers", "Hong Kong ID numbers", "Payment card numbers (about 43,000)"],
  description="In April 2018 Hong Kong Broadband Network said hackers had got into an inactive database from 2012 holding data of about 380,000 current and former customers and service applicants, including about 43,000 card numbers.",
  source_name="Hong Kong Privacy Commissioner", source_url="https://www.pcpd.org.hk/english/news_events/media_statements/press_20190221.html",
  disclosed="2018-04",
  outcomes=[{"kind": "investigation", "text": "The Privacy Commissioner found HKBN broke data protection rules by keeping old customer data too long and not securing it, and ordered it to fix this.", "year": 2019}]),

 co("KT", "kt.com", ["KT Corporation", "Korea Telecom", "olleh"],
  title="2014 theft of mobile customer data", date="2013-02",
  affected="About 12 million customers",
  categories=["Names", "Resident registration numbers", "Phone numbers", "Home addresses", "Bank account numbers", "Payment card numbers"],
  description="In March 2014 South Korean police said two hackers had used a program to pull data on about 12 million KT mobile customers from its website over about a year, and sold it to telemarketers. It was KT’s second big leak in two years.",
  source_name="The Korea Herald", source_url="https://www.koreaherald.com/view.php?ud=20140306001345",
  disclosed="2014-03"),

 co("Interpark", "interpark.com", ["Interpark Triple", "NOL Universe"],
  title="2016 theft of shopping site member data", date="2016-05",
  affected="About 10.3 million members",
  categories=["Names", "Usernames", "Email addresses", "Home addresses", "Phone numbers", "Passwords (hashed)"],
  description="In May 2016 North Korea-linked hackers sent malware to an Interpark employee by email and used it to take data on about 10.3 million members of the South Korean online shopping site, then demanded about ₩3 billion in bitcoin. Interpark didn’t pay.",
  source_name="The Korea Herald", source_url="https://www.koreaherald.com/view.php?ud=20160728000923",
  disclosed="2016-07",
  outcomes=[{"kind": "fine", "text": "South Korea’s communications regulator fined Interpark about ₩4.5 billion, then a record.", "year": 2016}]),

 co("KB Kookmin Card", "kbcard.com", ["KB Card", "KB Financial"],
  title="2013 theft of cardholder data by a contractor", date="2013-06", timing_unclear=True,
  affected="About 104 million records covering about 85 million accounts at three card firms",
  categories=["Names", "Resident registration numbers", "Phone numbers", "Home addresses", "Payment card numbers", "Card expiry dates", "Income and credit ratings"],
  description="In January 2014 South Korean prosecutors said a worker at the Korea Credit Bureau, hired to build fraud detection systems, had copied about 104 million records from KB Kookmin Card, Lotte Card and NH NongHyup Card onto a USB drive and sold some to marketers. The card firms’ executives resigned and customers rushed to replace cards.",
  source_name="South Korea Financial Services Commission", source_url="https://fsc.go.kr/eng/pr010101/22048",
  disclosed="2014-01",
  outcomes=[{"kind": "order", "text": "Regulators suspended the three card firms from signing up new customers for three months.", "year": 2014}]),

 co("SK Communications", "skcomms.co.kr", ["Nate", "Cyworld", "SK Comms"],
  title="2011 theft of Nate and Cyworld member data", date="2011-07",
  affected="About 35 million members",
  categories=["Names", "Usernames", "Resident registration numbers", "Phone numbers", "Email addresses", "Passwords (encrypted)"],
  description="In July 2011 hackers, said by Korean police to be from China, got into SK Communications, which ran the Nate portal and the Cyworld social network, and took data on about 35 million people, most of South Korea’s population at the time.",
  source_name="Reuters", source_url="https://www.reuters.com/article/us-korea-hacking-idUSTRE76S1XV20110729",
  disclosed="2011-07"),

 co("Yes24", "yes24.com", [],
  title="2025 ransomware attack on a book and ticket seller", date="2025-06",
  affected="Yes24 gave no total",
  categories=["Service outage", "Customer account and order data"],
  description="On 9 June 2025 ransomware took down Yes24, one of South Korea’s largest online book and concert ticket sellers, for about four days, and it was hit again in August. Yes24 apologised and offered customers compensation.",
  source_name="The Korea Herald", source_url="https://www.koreaherald.com/article/10508877",
  disclosed="2025-06"),

 co("Weibo", "weibo.com", ["Sina Weibo"],
  title="2019 scraping of user phone numbers", date="2019-01", timing_unclear=True,
  affected="About 538 million users, according to the seller",
  categories=["Phone numbers", "Usernames", "Gender and location"],
  description="In March 2020 data on about 538 million Weibo users was offered for sale, including 172 million phone numbers. Weibo said the phone numbers had been gathered in 2019 by abusing its contact matching feature and that no passwords were taken.",
  source_name="ZDNet", source_url="https://www.zdnet.com/article/hacker-selling-data-of-538-million-weibo-users/",
  disclosed="2020-03"),

 dict(co("Jubilant FoodWorks", "jubilantfoodworks.com", ["Domino's India", "Domino’s India"],
  title="2021 theft of Domino’s India customer orders", date="2021-03",
  affected="About 180 million order records, according to the seller",
  categories=["Names", "Phone numbers", "Email addresses", "Delivery addresses", "Order details"],
  description="In April 2021 a seller offered what it claimed was data on about 180 million Domino’s India orders, including names, phone numbers and delivery addresses. Jubilant FoodWorks, which runs Domino’s in India, said it had an information security incident on 24 March 2021 and that no card or financial data was taken.",
  source_name="The News Minute", source_url="https://www.thenewsminute.com/article/dominos-pizza-data-breach-jubilant-foodworks-says-no-financial-data-leaked-147572",
  disclosed="2021-05"), domains=["dominos.co.in"]),

 co("BigBasket", "bigbasket.com", ["Tata BigBasket"],
  title="2020 theft of grocery app accounts", date="2020-10",
  affected="About 20 million users",
  categories=["Names", "Email addresses", "Phone numbers", "Home addresses", "Dates of birth", "Passwords (hashed)", "IP addresses"],
  description="In November 2020 data on about 20 million users of BigBasket, an Indian online grocery service, was offered for sale. BigBasket said it was aware of a breach, had filed a police complaint, and did not store card details.",
  source_name="Business Standard", source_url="https://www.business-standard.com/article/companies/bigbasket-database-of-20-million-customers-hacked-120110800800_1.html",
  disclosed="2020-11"),

 co("Unacademy", "unacademy.com", [],
  title="2020 theft of learner accounts", date="2020-01",
  affected="About 11 million accounts, Unacademy said; the seller claimed about 22 million",
  categories=["Usernames", "Email addresses", "Passwords (hashed)", "Names"],
  description="In May 2020 data on about 22 million users of Unacademy, an Indian online learning company, was offered for sale. Unacademy confirmed a breach of about 11 million accounts, saying only basic account details were taken and no financial data.",
  source_name="The News Minute", source_url="https://www.thenewsminute.com/atom/unacademy-assures-users-sensitive-info-safe-after-admitting-data-breach-124171",
  disclosed="2020-05"),

 co("Upstox", "upstox.com", ["RKSV Securities"],
  title="2021 theft of investor KYC data", date="2021-04",
  affected="Upstox gave no total; a security researcher put it at about 2.5 million customers",
  categories=["Names", "Phone numbers", "Email addresses", "Bank account details", "ID documents and KYC information"],
  description="In April 2021 Upstox, a large Indian stock trading app, said someone had got unauthorised access to customer data held by an outside storage provider, including identity documents, and reset passwords. It said customer funds and securities were safe.",
  source_name="Business Standard", source_url="https://www.business-standard.com/article/companies/upstox-alerts-users-of-data-breach-says-funds-securities-remain-safe-121041100455_1.html",
  disclosed="2021-04"),

 co("AOL", "aol.com", ["AOL Mail", "America Online"],
  title="2014 theft of email account data", date="2014-04",
  affected="AOL gave no total; it said about 2% of accounts were used to send spoofed spam",
  categories=["Email addresses", "Home addresses", "Address books", "Passwords (encrypted)", "Security questions and answers (encrypted)"],
  description="In April 2014 AOL said hackers had taken data on a significant number of its email users, including addresses, contact lists, encrypted passwords and encrypted security answers. Spammers used it to send messages that looked like they came from about 2% of AOL accounts. AOL told users to change passwords and security questions and said no card data was taken.",
  source_name="NBC News", source_url="https://www.nbcnews.com/tech/security/youve-got-hacked-aol-confirms-significant-number-mail-users-hit-n91701",
  disclosed="2014-04"),

 co("Cebuana Lhuillier", "cebuanalhuillier.com", ["PJ Lhuillier"],
  title="2019 hack of a marketing email server", date="2019-01",
  affected="About 900,000 customers",
  categories=["Names", "Dates of birth", "Home addresses", "Income sources"],
  description="In January 2019 Cebuana Lhuillier, the largest pawnshop and money transfer chain in the Philippines, said hackers had got into a marketing email server and taken data on about 900,000 customers. It said no transaction data was affected.",
  source_name="The Philippine Star", source_url="https://www.philstar.com/business/2019/01/19/1886427/cebuana-lhuillier-hit-data-breach",
  disclosed="2019-01"),

 co("Netshoes", "netshoes.com.br", [],
  title="2018 leak of shopper data", date="2017-12", timing_unclear=True,
  affected="About 2 million customers",
  categories=["Names", "CPF tax ID numbers", "Email addresses", "Dates of birth", "Order history"],
  description="In early 2018 data on about 2 million customers of Netshoes, a Brazilian online sports shop, was published online. Prosecutors in Brazil’s Federal District investigated and said the company had failed to protect customers.",
  source_name="Tecnoblog", source_url="https://tecnoblog.net/noticias/netshoes-acordo-mpdft-vazamento-dados/",
  disclosed="2018-01",
  outcomes=[{"kind": "settlement", "text": "Netshoes agreed to pay R$500,000 in a settlement with Brazilian prosecutors.", "year": 2019}]),

 co("Loblaw", "loblaw.ca", ["PC Optimum", "Shoppers Drug Mart", "President's Choice"],
  title="2018 takeover of PC Optimum loyalty accounts", date="2018-03",
  affected="Loblaw gave no total",
  categories=["Account logins (taken from somewhere else)", "Loyalty point balances"],
  description="In 2018 criminals used email and password pairs stolen from other sites to log in to PC Optimum loyalty accounts, Canada’s largest points program run by Loblaw and Shoppers Drug Mart, and spent members’ points. Loblaw said its own systems were not breached, blamed reused passwords and restored lost points.",
  source_name="CBC News", source_url="https://www.cbc.ca/news/business/pc-optimum-points-stolen-1.4586135",
  disclosed="2018-04"),

 co("London Drugs", "londondrugs.com", [],
  title="2024 LockBit ransomware attack", date="2024-04",
  affected="Employees; no customer data, London Drugs said",
  categories=["Employee personal information", "Store closures"],
  description="On 28 April 2024 a cyberattack forced London Drugs to close all its 79 stores in western Canada for about a week. The LockBit gang demanded $25 million and, when the chain refused, leaked files it said came from head office. London Drugs said employee data may have been included.",
  source_name="The Register", source_url="https://www.theregister.com/2024/05/22/london_drugs_ransomware/",
  disclosed="2024-04"),

 co("Nova Scotia Power", "nspower.ca", ["Emera"],
  title="2025 ransomware attack on a power company", date="2025-03",
  affected="About 280,000 customers",
  categories=["Names", "Home addresses", "Phone numbers", "Email addresses", "Social Insurance numbers", "Driver’s license numbers", "Bank account numbers", "Power usage and billing history"],
  description="Hackers were inside Nova Scotia Power’s network from March 2025 and took customer data before the company found the attack in late April. It said the power grid was not affected, and that it did not pay a ransom, after which the data was published.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/nova-scotia-power-confirms-ransomware-attack-280k-notified-of-data-breach/",
  disclosed="2025-04"),

 co("Sobeys", "sobeys.com", ["Empire Company", "Safeway Canada", "IGA", "FreshCo"],
  title="2022 ransomware attack on a supermarket chain", date="2022-11",
  affected="Sobeys gave no total",
  categories=["Pharmacy and store systems outage", "Some employee data"],
  description="In November 2022 ransomware hit Sobeys, Canada’s second-largest grocer, disrupting pharmacies and stores across the country for days. Its owner Empire Company put the cost at about C$25 million.",
  source_name="BleepingComputer", source_url="https://www.bleepingcomputer.com/news/security/canadian-food-retail-giant-sobeys-hit-by-black-basta-ransomware/",
  disclosed="2022-11"),

 co("Tietoevry", "tietoevry.com", ["Tieto", "Tietoevry Sweden"],
  title="2024 Akira ransomware attack on a cloud provider", date="2024-01",
  affected="Dozens of Swedish customers, including government agencies and shops",
  categories=["Service outage"],
  description="On 19 January 2024 the Akira ransomware gang hit one of Tietoevry’s data centres in Sweden, taking down services for customers such as the government HR service, cinemas, shops and hospitals for days. Tietoevry, a Finnish IT company, said the attack was limited to one part of its Swedish infrastructure.",
  source_name="Reuters", source_url="https://www.reuters.com/technology/cybersecurity/finnish-it-company-tietoevry-hit-by-ransomware-attack-2024-01-21/",
  disclosed="2024-01"),

 co("Mango", "mango.com", [],
  title="2025 theft of marketing contact data through a supplier", date="2025-10", timing_unclear=True,
  affected="Mango gave no total",
  categories=["First names", "Country and postcode", "Email addresses", "Phone numbers"],
  description="In 2025 Mango, the Spanish fashion chain, told customers that one of its outside marketing suppliers had been breached and that contact details used for marketing campaigns had been taken. It said bank details, passwords and ID documents were not affected and that its own systems were not breached.",
  source_name="Security Affairs", source_url="https://securityaffairs.com/183435/data-breach/spanish-fashion-retailer-mango-disclosed-a-data-breach.html",
  disclosed="2025-10"),

 co("1&1", "1und1.de", ["1&1 Telecom", "United Internet"],
  title="Customer data given out to callers who knew only a name and birth date", date="2018-12", timing_unclear=True,
  affected="1&1 gave no total",
  categories=["Customer account details", "Phone numbers"],
  description="Germany’s federal data protection regulator found that callers to 1&1’s customer service could get extensive customer information just by giving a customer’s name and date of birth. The case came to light after a caller obtained a former partner’s new phone number.",
  source_name="German Federal Data Protection Commissioner", source_url="https://www.bfdi.bund.de/SharedDocs/Pressemitteilungen/EN/2019/30_BfDIverh%C3%A4ngtGeldbu%C3%9Fe1u1.html",
  disclosed="2019-12",
  outcomes=[{"kind": "fine", "text": "The German data protection regulator fined 1&1 €9.55 million.", "year": 2019},
            {"kind": "court", "text": "A court in Bonn cut the fine to €900,000.", "year": 2020}]),

 co("Darty", "darty.com", ["Fnac Darty"],
  title="Customer service requests left open online", date="2017-04", timing_unclear=True,
  affected="About 912,938 customer service requests",
  categories=["Names", "Home addresses", "Email addresses", "Phone numbers", "Order details"],
  description="France’s data protection regulator found that a flaw in an online form used by Darty, the electronics retailer, let anyone view about 912,938 customer service requests, with customers’ contact details and orders, just by changing a web address. Darty was told in 2017 but did not fix it in time.",
  source_name="Soulier Avocats", source_url="https://www.soulier-avocats.com/en/data-security-darty-sanctioned-by-the-french-data-protection-authority/",
  disclosed="2018-02",
  outcomes=[{"kind": "fine", "text": "France’s CNIL fined Darty €100,000.", "year": 2018}]),

 co("Dymocks", "dymocks.com.au", [],
  title="2023 leak of bookshop customer data", date="2023-09", timing_unclear=True,
  affected="About 836,000 customer records matched in the leak",
  categories=["Names", "Email addresses", "Dates of birth", "Home addresses", "Phone numbers", "Gender"],
  description="In September 2023 Dymocks, Australia’s biggest bookshop chain, said customer data had been found on the dark web, likely from an outside partner, and warned customers to watch for scams. It said it did not store card details.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/bookstore-chain-dymocks-discloses-data-breach-possibly-impacting-800k-customers/",
  disclosed="2023-09"),

 co("iiNet", "iinet.net.au", ["TPG Telecom"],
  title="2025 theft of customer contact list with an employee login", date="2025-08",
  affected="About 280,000 active email addresses and 20,000 landline numbers",
  categories=["Email addresses", "Landline phone numbers", "Usernames", "Home addresses (some)"],
  description="In August 2025 TPG Telecom said someone had used an employee’s stolen login to get into iiNet’s order management system and extract lists of customer email addresses and phone numbers. It said no ID documents or bank details were taken.",
  source_name="iiNet", source_url="https://help.iinet.net.au/information-on-cyber-incident",
  disclosed="2025-08"),

 co("Three UK", "three.co.uk", ["Three", "Hutchison 3G UK"],
  title="2016 phone upgrade fraud using staff logins", date="2016-11",
  affected="About 133,827 customers’ data accessed, by Three’s first count",
  categories=["Names", "Home addresses", "Phone numbers", "Dates of birth"],
  description="In November 2016 Three UK said criminals had used an employee login to get into its upgrade system, look up about 133,000 customers and order new phones in their names to steal. It said bank details were not accessed. Police arrested three men.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/details-133000-three-customers-stolen-hackers/",
  disclosed="2016-11"),

 co("Wonga", "wonga.com", [],
  title="2017 theft of payday loan customer data", date="2017-04",
  affected="About 245,000 customers in the UK and 25,000 in Poland",
  categories=["Names", "Email addresses", "Home addresses", "Phone numbers", "Bank account numbers and sort codes", "Partial card numbers", "Account balances"],
  description="In April 2017 Wonga, the UK payday lender, said someone had got illegal access to the data of up to 245,000 customers in the UK and about 25,000 in Poland. Wonga collapsed into administration the following year.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2017/04/10/pay-day-loan-firm-wonga-suffers-data-breach-affecting-up-to-270000/",
  disclosed="2017-04"),
]
have = {c["name"].lower() for c in d["companies"]}
for c in new:
    assert c["name"].lower() not in have, "already in the database: " + c["name"]
d["companies"] += new
d["updated"] = "2026-12-07"
DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("added %d companies, now %d" % (len(new), len(d["companies"])))
