"""Batch 18 (December 2026): shops, restaurants, hotels and entertainment. Records cite a regulator, court or the company where possible,
otherwise an established news outlet reporting the company's own confirmation.

Run from the repository root:  python3 tools/batches/2026-12-batch-18.py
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
 dict(co("Saks Fifth Avenue", "saksfifthavenue.com", ["Saks", "Saks Off 5th", "Lord & Taylor", "Hudson's Bay", "Hudson’s Bay"],
  title="2018 card theft from store tills", date="2017-05",
  affected="Hudson’s Bay gave no total; researchers put it at about 5 million cards",
  categories=["Payment card numbers", "Cardholder names"],
  description="In April 2018 Hudson’s Bay, then the owner of Saks Fifth Avenue, Saks Off 5th and Lord & Taylor, confirmed that card data had been stolen from tills in some of its North American stores, after a hacking group offered about 5 million card numbers for sale. It said online sales were not affected.",
  source_name="Fortune", source_url="https://fortune.com/2018/04/01/saks-fifth-avenue-lord-and-taylor-breach/",
  disclosed="2018-04"), domains=["saksoff5th.com"]),

 co("Macy’s", "macys.com", ["Macys", "Macy's"],
  title="2019 card skimming code on the checkout page", date="2019-10",
  affected="Macy’s gave no total",
  categories=["Names", "Home addresses", "Phone numbers", "Email addresses", "Payment card numbers", "Card security codes"],
  description="From 7 to 15 October 2019 hackers hid code on macys.com’s checkout and wallet pages that copied card details and contact information as customers typed them. Macy’s removed it when it was found and offered affected customers identity protection.",
  source_name="BleepingComputer", source_url="https://www.bleepingcomputer.com/news/security/macys-customer-payment-info-stolen-in-magecart-data-breach/",
  disclosed="2019-11"),

 co("Hy-Vee", "hy-vee.com", ["Hy Vee"],
  title="2019 card theft at fuel pumps and restaurants", date="2018-11",
  affected="Hy-Vee gave no total",
  categories=["Payment card numbers", "Card expiry dates", "Cardholder names"],
  description="In 2019 Hy-Vee, a Midwest US supermarket chain, said malware on payment systems at its fuel pumps, drive-thru coffee shops and restaurants had copied card details from late 2018 to mid 2019. It said its grocery tills and pharmacies were not affected.",
  source_name="Hy-Vee", source_url="https://www.hy-vee.com/corporate/news-events/announcements/notice-of-payment-card-data-incident-3/",
  disclosed="2019-08"),

 co("Schnucks", "schnucks.com", ["Schnuck Markets"],
  title="2013 card theft at supermarket tills", date="2012-12",
  affected="About 2.4 million payment cards",
  categories=["Payment card numbers", "Card expiry dates"],
  description="In 2013 Schnucks, a supermarket chain in the US Midwest, said malware on its payment systems had copied card details at 79 of its stores between December 2012 and March 2013, and that about 2.4 million cards may have been exposed.",
  source_name="Reuters", source_url="https://www.reuters.com/article/us-schnucks-breach-idUSBRE93D0SW20130414",
  disclosed="2013-03"),

 co("Claire’s", "claires.com", ["Claires", "Claire's"],
  title="2020 card skimming code on its website", date="2020-04",
  affected="Claire’s gave no total",
  categories=["Names", "Payment card numbers", "Card security codes", "Billing addresses"],
  description="In June 2020 Claire’s, the jewellery and accessories chain, said it had found code on its online shop that tried to copy card details at checkout while its stores were closed for the pandemic. It removed the code and told customers to watch their card statements.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/magecart-hackers-hit-claires-intersport/",
  disclosed="2020-06"),

 co("Hanna Andersson", "hannaandersson.com", [],
  title="2019 card skimming code on its website", date="2019-09",
  affected="Hanna Andersson gave no total; the settlement covered more than 200,000 customers",
  categories=["Names", "Shipping addresses", "Billing addresses", "Payment card numbers", "Card security codes"],
  description="From September to November 2019 hackers hid card skimming code on the online shop of Hanna Andersson, a children’s clothing company. It was found when card data was offered for sale, and the company notified affected customers.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/hanna-andersson-data-breach-hackers-compromise-website-childrens-clothier/",
  disclosed="2020-01",
  outcomes=[{"kind": "settlement", "text": "Hanna Andersson paid $400,000 to settle one of the first lawsuits under the California Consumer Privacy Act.", "year": 2021}]),

 co("Warby Parker", "warbyparker.com", [],
  title="2018 login attacks on customer accounts", date="2018-09",
  affected="197,986 people",
  categories=["Names", "Mailing addresses", "Email addresses", "Payment card information (partial)", "Eyewear prescriptions and health information"],
  description="From September to November 2018 attackers used email and password pairs stolen elsewhere to log in to Warby Parker customer accounts. The US health department found the company had not properly assessed the risks to customers’ health data or put in place enough safeguards.",
  source_name="US Department of Health and Human Services", source_url="https://www.hhs.gov/press-room/hhs-ocr-warby-parker-hipaa-penalty.html",
  disclosed="2018-11",
  outcomes=[{"kind": "fine", "text": "The US health department fined Warby Parker $1.5 million.", "year": 2025}]),

 co("Zappos", "zappos.com", [],
  title="2012 theft of customer accounts", date="2012-01",
  affected="About 24 million customers",
  categories=["Names", "Email addresses", "Billing addresses", "Shipping addresses", "Phone numbers", "Last four digits of payment cards", "Passwords (hashed)"],
  description="In January 2012 Zappos, the online shoe shop owned by Amazon, said hackers had got into its systems and taken customer data on about 24 million accounts. It said full card numbers were not taken and reset every password.",
  source_name="IEEE Spectrum", source_url="https://spectrum.ieee.org/zapposcom-customer-database-breached-info-on-more-than-24-million-customers-potentially-accessed",
  disclosed="2012-01"),

 co("Chili’s", "chilis.com", ["Chilis", "Chili's", "Brinker International"],
  title="2018 card theft at restaurant tills", date="2018-03",
  affected="Brinker gave no total",
  categories=["Payment card numbers", "Cardholder names"],
  description="In May 2018 Brinker International said malware had copied card details at some Chili’s restaurants in the US between March and April 2018. It said it had removed the malware and offered free credit monitoring.",
  source_name="Brinker International", source_url="https://www.brinker.com/notice/",
  disclosed="2018-05"),

 co("Checkers", "checkers.com", ["Checkers & Rally’s", "Rally's", "Rally’s"],
  title="2019 card theft at restaurant tills", date="2015-12",
  affected="Customers at 102 restaurants; no total given",
  categories=["Payment card numbers", "Card security codes", "Card expiry dates", "Cardholder names"],
  description="In May 2019 the Checkers and Rally’s burger chain said malware had been copying card details at 102 of its restaurants in 20 US states, at a few for several years. It removed the malware and offered advice to customers.",
  source_name="Security Affairs", source_url="https://securityaffairs.com/86342/breaking-news/checkers-card-breach.html",
  disclosed="2019-05"),

 co("Landry’s", "landrysinc.com", ["Landrys", "Landry's", "Golden Nugget", "Bubba Gump"],
  title="2019 card theft at restaurant tills", date="2019-01",
  affected="Landry’s gave no total",
  categories=["Payment card numbers", "Card expiry dates", "Cardholder names", "Card security codes (some)"],
  description="In December 2019 Landry’s, which owns restaurants such as Bubba Gump and the Golden Nugget casinos, said malware on order-entry systems had copied card data when staff swiped customer cards on the wrong devices during 2019.",
  source_name="The Hacker News", source_url="https://thehackernews.com/2020/01/landry-pos-malware-attack.html",
  disclosed="2020-01"),

 co("Jimmy John’s", "jimmyjohns.com", ["Jimmy Johns", "Jimmy John's"],
  title="2014 card theft at sandwich shops", date="2014-06",
  affected="Customers at 216 shops; no total given",
  categories=["Payment card numbers", "Card expiry dates", "Card security codes", "Cardholder names"],
  description="In September 2014 the Jimmy John’s sandwich chain said a hacker had used stolen login details of one of its till suppliers to install card-copying malware at 216 shops between June and September 2014.",
  source_name="KrebsOnSecurity", source_url="https://krebsonsecurity.com/2014/09/jimmy-johns-confirms-breach-at-216-stores/",
  disclosed="2014-09"),

 co("Jason’s Deli", "jasonsdeli.com", ["Jasons Deli", "Jason's Deli"],
  title="2017 card theft at restaurant tills", date="2017-06",
  affected="About 2 million payment cards",
  categories=["Payment card numbers", "Card security codes", "Card expiry dates", "Cardholder names"],
  description="In January 2018 Jason’s Deli said malware on tills at 164 of its restaurants had copied card data from June to December 2017, about 2 million cards, which had shown up for sale on criminal sites.",
  source_name="Nation’s Restaurant News", source_url="https://www.nrn.com/restaurant-technology/jason-s-deli-warns-of-data-breach",
  disclosed="2017-12"),

 co("Eddie Bauer", "eddiebauer.com", [],
  title="2016 card theft at store tills", date="2016-01",
  affected="Customers at all of its about 350 stores; no total given",
  categories=["Payment card numbers", "Cardholder names", "Card expiry dates"],
  description="In August 2016 Eddie Bauer, the outdoor clothing chain, said malware had been copying card details at all its stores in the US and Canada from January to July 2016. It said online sales were not affected.",
  source_name="KrebsOnSecurity", source_url="https://krebsonsecurity.com/2016/08/malware-infected-all-eddie-bauer-stores-in-u-s-canada/",
  disclosed="2016-08"),

 co("Newegg", "newegg.com", [],
  title="2018 card skimming code on the checkout page", date="2018-08",
  affected="Newegg gave no total",
  categories=["Payment card numbers", "Card security codes", "Card expiry dates", "Names", "Billing addresses"],
  description="From 14 August to 18 September 2018 the Magecart group hid a few lines of code on Newegg’s checkout page that sent card details to a lookalike website as customers paid. Newegg removed it and emailed customers who had shopped in that time.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2018/09/19/newegg-credit-card-data-breach/",
  disclosed="2018-09"),

 co("Bonobos", "bonobos.com", [],
  title="2021 theft of a customer database backup", date="2021-01",
  affected="Bonobos gave no total; the leaked file held about 2.8 million unique email addresses",
  categories=["Names", "Email addresses", "Phone numbers", "Home addresses", "Passwords (hashed)", "Partial card numbers"],
  description="In January 2021 hackers downloaded a backup of Bonobos’ customer database from an outside cloud service and leaked it on a hacking forum. Bonobos, the menswear brand, confirmed the breach and reset passwords, saying card numbers were not exposed in full.",
  source_name="BleepingComputer", source_url="https://www.bleepingcomputer.com/news/security/bonobos-clothing-store-suffers-a-data-breach-hacker-leaks-70gb-database/",
  disclosed="2021-01"),

 co("Amazon", "amazon.com", ["Amazon.com", "AWS"],
  title="2023 theft of employee contact details through a supplier", date="2023-05",
  affected="Employees; Amazon gave no total",
  categories=["Names", "Work email addresses", "Work phone numbers", "Office locations"],
  description="In November 2024 Amazon confirmed that work contact details of its employees had been taken from a property management supplier during the 2023 MOVEit attacks and leaked online. It said Amazon’s own systems and customer data were not affected.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/amazon-employee-data-leaked-by-hacker/",
  disclosed="2024-11"),

 co("IHG", "ihg.com", ["InterContinental Hotels Group", "Holiday Inn", "Crowne Plaza"],
  title="2016 card theft at hotel front desks", date="2016-09",
  affected="Guests at about 1,200 franchise hotels; no total given",
  categories=["Payment card numbers", "Card expiry dates", "Card security codes", "Cardholder names"],
  description="In April 2017 InterContinental Hotels Group said malware on front desk payment systems had copied guests’ card details at about 1,200 franchised Holiday Inn and other hotels in the US from September to December 2016.",
  source_name="Fortune", source_url="https://fortune.com/2017/04/19/intercontinental-hotels-malware/",
  disclosed="2017-04"),

 co("Omni Hotels", "omnihotels.com", ["Omni Hotels & Resorts"],
  title="2024 ransomware attack on a hotel chain", date="2024-03",
  affected="Omni gave no total",
  categories=["Names", "Email addresses", "Mailing addresses", "Loyalty program details"],
  description="On 29 March 2024 ransomware shut down Omni Hotels’ systems, leaving guests unable to book, check in or use room keys for days. Omni later said guest names, contact details and loyalty data were taken, but not payment cards or Social Security numbers. The Daixin gang claimed the attack.",
  source_name="BleepingComputer", source_url="https://www.bleepingcomputer.com/news/security/omni-hotels-confirms-cyberattack-behind-ongoing-it-outage/",
  disclosed="2024-04"),

 co("Radisson", "radissonhotels.com", ["Radisson Hotel Group", "Radisson Rewards"],
  title="2018 theft of loyalty member data", date="2018-09",
  affected="Fewer than 10% of Radisson Rewards members",
  categories=["Names", "Home addresses", "Email addresses", "Phone numbers", "Loyalty program details"],
  description="In October 2018 Radisson Hotel Group said someone had got into its systems in September and taken profile data of fewer than 10% of Radisson Rewards members. It said no card details or passwords were taken and changed affected members’ account numbers.",
  source_name="Security Affairs", source_url="https://securityaffairs.com/77530/data-breach/radisson-hotel-group-data-breach.html",
  disclosed="2018-10"),

 co("Motel One", "motel-one.com", [],
  title="2023 ransomware attack on a hotel chain", date="2023-09",
  affected="About 150 card holders, and guest addresses",
  categories=["Payment card numbers", "Guest home addresses", "Booking details"],
  description="In October 2023 Motel One, a German budget hotel chain, said ransomware attackers had got into its systems and taken customer addresses and about 150 card numbers. It said its hotels kept running normally. The ALPHV gang claimed the attack.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2023/10/03/motel-one-says-ransomware-gang-stole-customer-credit-card-data/",
  disclosed="2023-10"),

 co("Huazhu Group", "huazhu.com", ["H World Group", "Huazhu Hotels", "Hanting"],
  title="2018 hotel guest data offered for sale", date="2018-08", timing_unclear=True,
  affected="About 130 million guests, according to the seller",
  categories=["Names", "ID card numbers", "Phone numbers", "Email addresses", "Hotel stay and booking records"],
  description="In August 2018 data on about 130 million guests of Huazhu Group, one of China’s largest hotel companies, was offered for sale online, including ID numbers and stay records. Huazhu said it had reported the leak to police and was investigating; a staff member was suspected of uploading database details to a code site.",
  source_name="Reuters", source_url="https://www.reuters.com/article/us-china-cyber-huazhu-idUSKCN1LE0D5",
  disclosed="2018-08"),

 co("Disney", "disney.com", ["The Walt Disney Company", "Walt Disney"],
  title="2024 leak of internal Slack messages", date="2024-05",
  affected="Employees; no customer data, Disney said",
  categories=["Internal messages", "Some employee and customer personal information"],
  description="In July 2024 a hacker leaked about 1.1TB of Disney’s internal Slack messages and files, after tricking an employee into installing malware disguised as an AI art tool. Disney confirmed it was investigating and later moved off Slack.",
  source_name="US Department of Justice", source_url="https://www.justice.gov/usao-cdca/pr/santa-clarita-man-agrees-plead-guilty-hacking-disney-employees-computer-downloading",
  disclosed="2024-07",
  outcomes=[{"kind": "court", "text": "A California man agreed to plead guilty to hacking the employee’s computer.", "year": 2025}]),

 co("HBO", "hbo.com", ["Home Box Office", "HBO Max"],
  title="2017 theft of unreleased shows and scripts", date="2017-07",
  affected="No customer data, HBO said",
  categories=["Unreleased episodes and scripts", "Some employee personal information"],
  description="In July 2017 a hacker stole about 1.5TB of data from HBO, including unaired episodes and Game of Thrones scripts, and leaked some of it while demanding millions in bitcoin. HBO confirmed the attack.",
  source_name="US Attorney’s Office, Southern District of New York", source_url="https://www.justice.gov/usao-sdny/pr/acting-manhattan-us-attorney-announces-charges-against-iranian-national-conducting",
  disclosed="2017-07",
  outcomes=[{"kind": "court", "text": "An Iranian man was charged in the US with the hack and extortion.", "year": 2017}]),

 co("Uniqlo", "uniqlo.com", ["Fast Retailing", "GU"],
  title="2019 login attacks on online shop accounts", date="2019-04",
  affected="461,091 accounts in Japan",
  categories=["Names", "Home addresses", "Phone numbers", "Email addresses", "Dates of birth", "Order history", "Partial card details"],
  description="In May 2019 Fast Retailing, Uniqlo’s owner, said attackers had used email and password pairs stolen elsewhere to log in to 461,091 accounts on its Japanese Uniqlo and GU online shops in April and May, and reset their passwords.",
  source_name="Dark Reading", source_url="https://www.darkreading.com/attacks-breaches/uniqlo-parent-company-says-hack-compromised-461-091",
  disclosed="2019-05"),

 co("7-Eleven Japan", "sej.co.jp", ["7pay", "Seven-Eleven Japan"],
  title="2019 takeover of 7pay mobile payment accounts", date="2019-07",
  affected="808 customers lost about ¥38.6 million",
  categories=["Account logins", "Mobile payment account balances"],
  description="Days after it launched in July 2019, criminals took over accounts on 7pay, Seven-Eleven Japan’s payment app, by abusing a weak password reset feature, and ran up about ¥38.6 million in charges on 808 accounts. 7-Eleven refunded customers and shut 7pay down that September.",
  source_name="The Japan Times", source_url="https://www.japantimes.co.jp/news/2019/08/01/business/corporate-business/7-eleven-scraps-7pay-smartphone-payment-system/",
  disclosed="2019-07"),

 co("Rakuten", "rakuten.co.jp", ["Rakuten Ichiba", "Rakuten Group"],
  title="2020 customer data exposed by a cloud setting", date="2016-01",
  affected="About 1.49 million records",
  categories=["Names", "Email addresses", "Phone numbers", "Business addresses", "Business deal information"],
  description="In December 2020 Rakuten said a security setting mistake in an outside cloud sales management system had let outsiders reach data from January 2016 to November 2020. It covered about 1.38 million records on businesses and shop owners who had asked about selling on Rakuten Ichiba, plus applicants for Rakuten Card business loans and Rakuten Edy services, about 1.49 million in all. It said it had seen no harm to customers.",
  source_name="Rakuten Group", source_url="https://corp.rakuten.co.jp/news/update/2020/1225_01.html",
  disclosed="2020-12"),

 co("Mercado Libre", "mercadolibre.com", ["Mercado Livre", "MercadoLibre"],
  title="2022 theft of source code and user data", date="2022-03",
  affected="About 300,000 users",
  categories=["Some user personal information", "Source code"],
  description="In March 2022 Mercado Libre, Latin America’s biggest online marketplace, said part of its source code had been accessed and that data of about 300,000 users had been exposed, out of its 140 million. It said it had no sign that passwords, account balances or card data were taken. The Lapsus$ group claimed it.",
  source_name="Reuters", source_url="https://www.reuters.com/technology/mercadolibre-says-some-source-code-was-accessed-data-300000-users-exposed-2022-03-07/",
  disclosed="2022-03"),

 co("BJ’s Wholesale Club", "bjs.com", ["BJs", "BJ's Wholesale Club"],
  title="2003 to 2004 theft of card data from store systems", date="2003-07",
  affected="Card data used for millions of dollars of fraud; no total given",
  categories=["Payment card numbers", "Card expiry dates"],
  description="The US Federal Trade Commission found that BJ’s Wholesale Club kept card data longer than needed, used default passwords and left its store wireless networks open, letting criminals steal card details that were then used for millions of dollars in fraudulent purchases.",
  source_name="US Federal Trade Commission", source_url="https://www.ftc.gov/news-events/news/press-releases/2005/06/bjs-wholesale-club-settles-ftc-charges",
  disclosed="2004-03",
  outcomes=[{"kind": "order", "text": "The FTC ordered BJ’s to run a security program with outside audits for 20 years.", "year": 2005}]),

 co("DSW", "dsw.com", ["Designer Shoe Warehouse", "Designer Brands"],
  title="2004 to 2005 theft of card data from shoe stores", date="2004-11",
  affected="About 1.4 million cards and 96,000 checking accounts",
  categories=["Payment card numbers", "Bank account numbers from cheques", "Driver’s license numbers"],
  description="The US Federal Trade Commission found that DSW stored card and cheque data it didn’t need, didn’t limit access to its in-store wireless networks, and let hackers take data on about 1.4 million cards and 96,000 checking accounts from 108 stores.",
  source_name="US Federal Trade Commission", source_url="https://www.ftc.gov/news-events/news/press-releases/2005/12/dsw-inc-settles-ftc-charges",
  disclosed="2005-03",
  outcomes=[{"kind": "order", "text": "The FTC ordered DSW to run a security program with outside audits for 20 years.", "year": 2006}]),
]
have = {c["name"].lower() for c in d["companies"]}
for c in new:
    assert c["name"].lower() not in have, "already in the database: " + c["name"]
d["companies"] += new
d["updated"] = "2026-12-07"
DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("added %d companies, now %d" % (len(new), len(d["companies"])))
