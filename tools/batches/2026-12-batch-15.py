"""Batch 15 (December 2026): older well-known breaches, restaurants, carmakers, and companies in Asia, Canada and France. Records cite a regulator or the
company where possible, otherwise an established news outlet reporting the company's own confirmation.

Run from the repository root:  python3 tools/batches/2026-12-batch-15.py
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
 co("FriendFinder Networks", "adultfriendfinder.com", ["Adult FriendFinder", "AdultFriendFinder", "Penthouse.com", "Cams.com"],
  title="2016 theft of more than 400 million accounts", date="2016-10",
  affected="About 412 million accounts across six sites",
  categories=["Usernames", "Email addresses", "Passwords (plain text or weakly hashed)", "Dates of last visit"],
  description="In October 2016 hackers took account data from six adult websites run by FriendFinder Networks, including AdultFriendFinder, about 412 million accounts in all. The data included more than 15 million accounts people had deleted, and most passwords were stored in plain text or with weak protection. FriendFinder said it had fixed the flaw and began notifying users. It had also been breached in 2015.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2016/11/13/friendfinder-hack-412-million-accounts-breached",
  disclosed="2016-11"),

 co("Evernote", "evernote.com", [],
  title="2013 hack that forced a password reset for all users", date="2013-03",
  affected="All users had to reset their passwords (about 50 million)",
  categories=["Usernames", "Email addresses", "Passwords (hashed)"],
  description="In March 2013 Evernote found that attackers had got into its network and reached usernames, email addresses and hashed passwords. It made all of its roughly 50 million users choose a new password. It said it found no sign that notes or other stored content were accessed.",
  source_name="ITPro", source_url="https://www.itpro.com/cloud-security/19349/evernote-confirms-hackers-accessed-user-login-details",
  disclosed="2013-03"),

 co("Imgur", "imgur.com", [],
  title="2014 theft of account logins, found in 2017", date="2014", timing_unclear=True,
  affected="About 1.7 million accounts",
  categories=["Email addresses", "Passwords (weakly hashed)"],
  description="In November 2017 the security researcher Troy Hunt told Imgur that email addresses and passwords of 1.7 million of its users were circulating. Imgur confirmed a breach dating from 2014, which it hadn’t known about, said passwords had been stored with an older, weaker method and made affected users change them.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2017/11/27/imgur-says-1-7m-emails-and-passwords-were-breached-in-2014-hack/",
  disclosed="2017-11"),

 co("Epsilon", "epsilon.com", ["Epsilon Data Management", "Alliance Data"],
  title="2011 theft of email lists from a marketing company", date="2011-03",
  affected="Customers of dozens of brands, including banks and retailers; Epsilon gave no total",
  categories=["Names", "Email addresses"],
  description="In March 2011 hackers got into Epsilon, which sent marketing emails for more than 2,500 companies, and took names and email addresses of customers of some of them, including Best Buy, Walgreens, Citi, JPMorgan Chase and Capital One. Those companies warned customers to watch for convincing phishing emails.",
  source_name="eWeek", source_url="https://www.eweek.com/security/epsilon-data-breach-hits-banks-retail-giants/",
  disclosed="2011-04"),

 co("RSA Security", "rsa.com", ["RSA", "RSA SecurID", "EMC"],
  title="2011 theft of SecurID login token secrets", date="2011-03",
  affected="SecurID customers; RSA offered to replace tokens for most of its 25,000 customer organisations",
  categories=["Information about SecurID two-factor login tokens"],
  description="In March 2011 attackers who sent phishing emails to staff got into RSA and took information about its SecurID tokens, used by companies and governments for two-factor login. The data was later used in an attempted attack on the US defence company Lockheed Martin, and RSA offered to replace tokens for most customers.",
  source_name="NBC News", source_url="https://www.nbcnews.com/news/amp/wbna43320710",
  disclosed="2011-03"),

 co("Sabre", "sabre.com", ["Sabre Hospitality Solutions", "SynXis"],
  title="2017 breach of a hotel booking system", date="2016-08",
  affected="About 1.3 million payment cards",
  categories=["Names", "Payment card numbers", "Card expiry dates", "Card security codes (some cards)", "Hotel booking details"],
  description="From August 2016 to March 2017 a hacker used stolen login details to get into SynXis, Sabre’s booking system used by thousands of hotels, and took card details from bookings. Some hotel guests weren’t told until 2018. In 2020 Sabre paid $2.4 million in a settlement with 27 US states and agreed to tighten security.",
  source_name="New York State Attorney General", source_url="https://ag.ny.gov/press-release/2020/attorney-general-james-helps-secure-24-million-sabre-after-data-breach",
  disclosed="2017-05",
  outcomes=[{"kind": "settlement", "text": "Paid $2.4 million to 27 US states", "year": 2020}]),

 co("Arby’s", "arbys.com", ["Arbys", "Inspire Brands"],
  title="Card-stealing malware at hundreds of restaurants", date="2016-10",
  affected="Card industry alerts estimated more than 355,000 cards",
  categories=["Payment card numbers"],
  description="From about October 2016 to January 2017 malware on payment systems at hundreds of company-owned Arby’s restaurants in the US stole card details. Arby’s confirmed it after the security journalist Brian Krebs reported warnings from banks. It said franchised restaurants were not affected.",
  source_name="KrebsOnSecurity", source_url="https://krebsonsecurity.com/2017/02/fast-food-chain-arbys-acknowledges-breach/",
  disclosed="2017-02"),

 dict(co("Earl Enterprises", "earlenterprise.com", ["Planet Hollywood", "Buca di Beppo", "Earl of Sandwich", "Chicken Guy!", "Mixology", "Tequila Taqueria"],
  title="Card-stealing malware at restaurants for ten months", date="2018-05",
  affected="More than 2 million cards were offered for sale; the company gave no total",
  categories=["Payment card numbers", "Card expiry dates", "Cardholder names (some cards)"],
  description="From May 2018 to March 2019 malware on payment systems at restaurants owned by Earl Enterprises, including Planet Hollywood, Buca di Beppo and Earl of Sandwich, stole card details. Krebs found more than 2 million of the cards for sale online. The company confirmed the breach in March 2019.",
  source_name="KrebsOnSecurity", source_url="https://krebsonsecurity.com/2019/03/a-month-after-2-million-customer-cards-sold-online-buca-di-beppo-parent-admits-breach/",
  disclosed="2019-03"), domains=["planethollywood.com", "bucadibeppo.com"]),

 co("P.F. Chang’s", "pfchangs.com", ["PF Changs", "P.F. Chang's China Bistro"],
  title="2014 theft of card data at 33 restaurants", date="2013-10",
  affected="Customers of 33 restaurants; no total given",
  categories=["Payment card numbers", "Cardholder names (some cards)", "Card expiry dates (some cards)"],
  description="From October 2013 to June 2014 attackers stole credit and debit card data at 33 P.F. Chang’s restaurants in the US. The company learned of it from the US Secret Service and switched to manual card machines while it investigated.",
  source_name="Fortune", source_url="https://fortune.com/2014/08/04/p-f-chang-restaurants-hit-with-data-breach",
  disclosed="2014-06"),

 co("Dairy Queen", "dairyqueen.com", ["DQ", "Orange Julius", "International Dairy Queen"],
  title="2014 Backoff malware at 395 stores", date="2014-08",
  affected="Customers of 395 Dairy Queen stores and one Orange Julius store in 46 US states",
  categories=["Names", "Payment card numbers", "Card expiry dates"],
  description="From August to October 2014 the Backoff malware stole payment card data at 395 Dairy Queen stores and one Orange Julius. Attackers had got in with stolen login details of a third-party supplier. Dairy Queen offered affected customers free identity protection.",
  source_name="eWeek", source_url="https://www.eweek.com/blogs/security-watch/dairy-queen-confirms-backoff-malware-breach/",
  disclosed="2014-10"),

 dict(co("Mercedes-Benz", "mercedes-benz.com", ["Mercedes-Benz USA", "MBUSA", "Mercedes"],
  title="Customer data left exposed by a supplier", date="2021-06", timing_unclear=True,
  affected="About 1.6 million records, of which fewer than 1,000 had sensitive details",
  categories=["Names", "Home addresses", "Email addresses", "Phone numbers", "Vehicles bought or considered", "Social Security numbers, driver’s licence and card numbers (fewer than 1,000 people)"],
  description="In June 2021 a supplier told Mercedes-Benz USA that customer and prospective customer data, collected from 2014 to 2017, had been left in an unsecured cloud storage space, which a researcher found. For fewer than 1,000 people this included Social Security, licence or card numbers; Mercedes offered them credit monitoring.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/mercedes-benz-usa-says-vendor-exposed-customer-information/",
  disclosed="2021-06"), domains=["mbusa.com"]),

 co("General Motors", "gm.com", ["GM", "Chevrolet", "Cadillac", "Buick", "GMC", "OnStar"],
  title="2022 takeover of customer accounts with reused passwords", date="2022-04",
  affected="GM gave no total",
  categories=["Account logins (email addresses and passwords reused from other breaches)", "Names", "Home addresses", "Phone numbers", "Saved locations", "Reward points"],
  description="In April 2022 criminals used email addresses and passwords stolen from other sites to log in to GM customer accounts, and in some cases swapped customers’ reward points for gift cards. GM said its own systems weren’t breached and restored the stolen points.",
  source_name="Malwarebytes", source_url="https://www.malwarebytes.com/blog/news/2022/05/general-motors-suffers-credential-stuffing-attack",
  disclosed="2022-05"),

 co("Costco", "costco.com", ["Costco Wholesale"],
  title="Card skimmer found in a warehouse store", date="2021", timing_unclear=True,
  affected="Customers who used one store’s card machine; no total given",
  categories=["Names", "Payment card numbers", "Card expiry dates", "Card security codes"],
  description="In 2021 Costco staff found a card-skimming device on a payment terminal in one of its warehouses. In November Costco wrote to customers who may have used it, saying the skimmer could have copied their card details.",
  source_name="Security Affairs", source_url="https://securityaffairs.com/124534/data-breach/costco-data-breach.html",
  disclosed="2021-11"),

 co("Kroger", "kroger.com", ["Kroger Health", "The Little Clinic", "Kroger Money Services"],
  title="2021 pharmacy data theft through a file-sharing supplier", date="2020-12",
  affected="About 2% of Kroger customers, mostly pharmacy and clinic customers, plus some staff",
  categories=["Names", "Contact details", "Dates of birth", "Social Security numbers (some people)", "Prescription and health insurance information"],
  description="In December 2020 hackers broke into Accellion’s old file-sharing software, which Kroger used, and took files with pharmacy and clinic customer data and some HR data. Kroger said its own systems weren’t affected and no card details or passwords were involved, and offered free credit monitoring.",
  source_name="Kroger", source_url="https://www.kroger.com/AccellionIncident",
  statement={"title": "Information About the Accellion Incident", "url": "https://www.kroger.com/AccellionIncident"},
  disclosed="2021-02"),

 co("Singapore Airlines", "singaporeair.com", ["SIA", "KrisFlyer"],
  title="2019 website bug showed members other people’s details", date="2019-01",
  affected="285 KrisFlyer members",
  categories=["Names", "Email addresses", "Frequent flyer numbers and transactions", "Flight booking details", "Passport details (seven members)"],
  description="On 4 January 2019 a change to Singapore Airlines’ website caused a bug that showed some KrisFlyer members another member’s account details if they logged in at the same time, in 285 cases. The airline said it was not an outside attack. Its frequent flyer data was also caught up in the 2021 breach at the airline IT supplier SITA.",
  source_name="Infosecurity Magazine", source_url="https://infosecurity-magazine.com/news/singapore-airlines-software-bug",
  disclosed="2019-01"),

 co("Telstra", "telstra.com.au", [],
  title="Employee data from 2017 leaked through a third party", date="2022-10",
  affected="About 30,000 current and former employees",
  categories=["Names", "Email addresses"],
  description="In October 2022 Telstra, Australia’s largest phone company, said a third-party staff rewards platform it stopped using in 2017 had been breached, exposing limited employee information. In December 2022 a separate error by Telstra published details of about 132,000 customers who had asked to be unlisted in phone directories.",
  source_name="Dark Reading", source_url="https://darkreading.com/attacks-breaches/aussie-telco-telstra-breached-reportedly-exposing-30-000-employees-data",
  disclosed="2022-10"),

 co("Singtel", "singtel.com", ["Singapore Telecommunications"],
  title="2021 theft through Accellion file-sharing software", date="2020-12", timing_unclear=True,
  affected="About 129,000 customers and 23 businesses",
  categories=["Names", "Dates of birth", "Phone numbers", "Home addresses", "National ID numbers", "Bank account details (some people)"],
  description="Hackers broke into Accellion’s old file-sharing software, which Singtel used, and took files with personal data of about 129,000 customers, as well as employee and supplier data. Singtel disclosed it in February 2021 and later confirmed that some of the data had been posted online.",
  source_name="GovInfoSecurity", source_url="https://www.govinfosecurity.com/singtel-confronts-multiple-data-leaks-a-20243",
  disclosed="2021-02"),

 co("Bell Canada", "bell.ca", ["Bell"],
  title="2018 theft of customer account details", date="2018-01", timing_unclear=True,
  affected="Fewer than 100,000 customers",
  categories=["Names", "Email addresses", "Account usernames and numbers", "Phone numbers"],
  description="In January 2018 Bell Canada said hackers had got customer names, email addresses, usernames and account numbers, its second breach in less than a year after about 1.9 million email addresses were taken in May 2017. Bell said no card or bank details were accessed and added extra identity checks to affected accounts.",
  source_name="CBC News", source_url="https://amp.cbc.ca/news/business/bell-canada-data-breach-1.4500156",
  disclosed="2018-01"),

 co("BMO Bank of Montreal", "bmo.com", ["BMO", "Bank of Montreal"],
  title="2018 theft of customer data with a ransom demand", date="2018-05", timing_unclear=True,
  affected="Tens of thousands of customers (first reported as part of about 90,000 at two banks)",
  categories=["Names", "Account numbers", "Social insurance numbers (some people)", "Account balances"],
  description="In May 2018 BMO and Simplii Financial said criminals claimed to have stolen customer data and demanded a ransom. The banks said the data could affect up to 90,000 customers between them, refused to pay and reimbursed any losses.",
  source_name="eWeek", source_url="https://www.eweek.com/security/two-canadian-banks-hit-with-data-breaches-90-000-affected/",
  disclosed="2018-05"),

 co("Simplii Financial", "simplii.com", ["Simplii", "CIBC"],
  title="2018 theft of customer data with a ransom demand", date="2018-05", timing_unclear=True,
  affected="About 40,000 customers at first estimate",
  categories=["Names", "Account numbers", "Social insurance numbers (some people)", "Account balances"],
  description="In May 2018 Simplii Financial, an online bank owned by CIBC, said criminals may have taken data of about 40,000 customers. It announced this together with BMO, which faced the same ransom demand. Simplii said it would reimburse any losses.",
  source_name="eWeek", source_url="https://www.eweek.com/security/two-canadian-banks-hit-with-data-breaches-90-000-affected/",
  disclosed="2018-05"),

 co("Mercari", "mercari.com", [],
  title="2021 data exposure through the Codecov supply-chain attack", date="2021-04",
  affected="27,927 records",
  categories=["Names and bank account details for sales payouts (17,085 users in Japan)", "Customer service records", "Employee and partner information"],
  description="In April 2021 attackers who had tampered with Codecov, a code testing tool, used it to reach part of Mercari’s source code, which contained some customer and business data. Mercari, a Japanese marketplace app, said 27,927 records were exposed, including payout records of 17,085 users, and found no misuse.",
  source_name="Mercari", source_url="https://about.mercari.com/en/press/news/articles/20210521_incident_report",
  statement={"title": "Incident report", "url": "https://about.mercari.com/en/press/news/articles/20210521_incident_report"},
  disclosed="2021-05"),

 co("Casio", "casio.com", ["Casio Computer"],
  title="2024 ransomware attack", date="2024-10",
  affected="About 8,500 people, mostly employees and business partners, plus 91 customers",
  categories=["Names", "Employee numbers", "Email addresses", "Business partner contact details", "Customer contact details (91 people)"],
  description="In October 2024 the Underground ransomware group attacked Casio, disrupted some services and published stolen data. Casio found personal data of 6,456 employees, 1,931 business partners and 91 customers was taken, but no card details. It refused to pay.",
  source_name="Casio", source_url="https://world.casio.com/news/2025/0107-incident/",
  statement={"title": "Investigation results of the ransomware attack", "url": "https://world.casio.com/news/2025/0107-incident/"},
  disclosed="2024-10"),

 co("Auchan", "auchan.fr", ["Auchan France", "Waaoh"],
  title="2024 theft of loyalty card customer data", date="2024-11", timing_unclear=True,
  affected="About 500,000 customers",
  categories=["Names", "Email addresses", "Home addresses", "Phone numbers", "Dates of birth", "Family composition (if given)", "Loyalty card numbers and balances"],
  description="In November 2024 the French supermarket chain Auchan said a cyber attack had exposed personal data of about 500,000 loyalty card customers. It said bank details, passwords and PIN codes were not affected. Auchan reported another theft of loyalty account data in August 2025.",
  source_name="Le Monde Informatique", source_url="https://www.lemondeinformatique.fr/actualites/lire-encore-pirate-auchan-alerte-sur-une-fuite-de-donnees-clients-97652.html",
  disclosed="2024-11"),

 co("Boulanger", "boulanger.com", [],
  title="2024 theft of delivery data", date="2024-09",
  affected="A few hundred thousand customers, Boulanger said",
  categories=["Names", "Delivery addresses", "Email addresses", "Phone numbers"],
  description="On the night of 6–7 September 2024 hackers took customer delivery data from Boulanger, a French electronics retailer. Boulanger said a few hundred thousand customers were affected, no bank details were taken and all customers had been informed. The hacker claimed far more records.",
  source_name="Clubic", source_url="https://www.clubic.com/actualite-536819-l-incident-est-clos-faut-il-s-inquieter-de-la-fuite-de-donnees-clients-de-boulanger.html",
  disclosed="2024-09"),
]

have = {c["name"].lower() for c in d["companies"]}
for c in new:
    assert c["name"].lower() not in have, "already in the database: " + c["name"]
d["companies"] += new
d["updated"] = "2026-12-06"
DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("added %d companies, now %d" % (len(new), len(d["companies"])))
