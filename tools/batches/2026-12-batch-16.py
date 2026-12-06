"""Batch 16 (December 2026): the last companies to reach 350, mostly supply-chain and well-known consumer breaches. Records cite a regulator or the
company where possible, otherwise an established news outlet reporting the company's own confirmation.

Run from the repository root:  python3 tools/batches/2026-12-batch-16.py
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

# ChoicePoint is now part of LexisNexis Risk Solutions, which gets its own record below.
for c in d["companies"]:
    if c["name"] == "ChoicePoint":
        c["aliases"] = [a for a in c["aliases"] if a != "LexisNexis Risk Solutions"]

new = [
 co("Verizon", "verizon.com", ["Verizon Wireless", "Verizon Communications"],
  title="2023 insider access to an employee file", date="2023-09",
  affected="63,206 people, mostly employees",
  categories=["Names", "Home addresses", "Dates of birth", "Social Security numbers", "Gender", "Union membership", "Salary and pay information"],
  description="On 21 September 2023 a Verizon employee opened a file with personal data of other employees without permission. Verizon found it in December, said it had no sign the data was misused or shared outside the company, and offered two years of credit monitoring. Customer data was not involved.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/verizon-discloses-internal-data-breach-impacting-63000-employees/",
  disclosed="2024-02"),

 co("Accenture", "accenture.com", [],
  title="2021 LockBit ransomware attack", date="2021-08",
  affected="Accenture gave no total",
  categories=["Proprietary company information"],
  description="In August 2021 the LockBit ransomware group claimed it had stolen 6TB of data from Accenture, the consulting firm, and demanded $50 million. Accenture said it contained the attack and restored systems from backups with no impact on operations or clients, and later confirmed in a regulatory filing that proprietary information had been taken.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/accenture-confirms-data-stolen-ransomware-attack/",
  disclosed="2021-08"),

 co("Hyundai", "hyundai.com", ["Hyundai Motor", "Hyundai Motor Europe"],
  title="2023 theft of car owner data in Italy and France", date="2023-03", timing_unclear=True,
  affected="Car owners and test drive customers in Italy and France; no total given",
  categories=["Email addresses", "Phone numbers", "Home addresses", "Vehicle chassis numbers"],
  description="In 2023 Hyundai told car owners and people who had booked test drives in Italy and France that someone had got into its systems and taken their contact details and car chassis numbers. It said no ID or financial details were involved and reported it to both countries’ data protection authorities.",
  source_name="Security Affairs", source_url="https://securityaffairs.com/144732/data-breach/hyundai-suffered-data-breach.html",
  disclosed="2023-04"),

 co("Volvo Cars", "volvocars.com", ["Volvo"],
  title="2021 theft of research and development data", date="2021-12",
  affected="No customer data, Volvo said",
  categories=["Research and development information"],
  description="In December 2021 Volvo Cars said someone had got into one of its file storage systems and taken a limited amount of research and development data. It said it saw no impact on the safety of customers’ cars or their personal data. The Snatch ransomware group later claimed the attack.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2021/12/10/volvo-had-some-rd-data-stolen-in-security-breach/",
  disclosed="2021-12"),

 co("Hot Topic", "hottopic.com", ["Hot Topic Rewards", "Torrid"],
  title="2023 takeover of rewards accounts with stolen passwords", date="2023-02",
  affected="Hot Topic gave no total",
  categories=["Account logins (taken from somewhere else)", "Names", "Email addresses", "Order history", "Phone numbers", "Dates of birth", "Mailing addresses", "Last four digits of saved payment cards"],
  description="Between February and June 2023 criminals used valid email addresses and passwords taken from elsewhere to log in to Hot Topic Rewards accounts in several waves of automated attacks. Hot Topic said its own systems were not the source, brought in outside experts and added bot protection.",
  source_name="California Attorney General (Hot Topic notice)", source_url="https://oag.ca.gov/system/files/Hot%20Topic%20Inc.%20-%20Notice%20to%20Consumers.pdf",
  disclosed="2023-08"),

 co("Ticketfly", "ticketfly.com", ["Eventbrite"],
  title="2018 hack of a ticket seller", date="2018-05",
  affected="About 27 million accounts (about 26 million unique email addresses)",
  categories=["Names", "Home addresses", "Email addresses", "Phone numbers"],
  description="In May 2018 a hacker defaced Ticketfly, a concert ticket website owned by Eventbrite, took it offline for about a week and stole customer data. Ticketfly said about 27 million accounts were affected, that card details and passwords were not taken, and made everyone reset their passwords.",
  source_name="Fortune", source_url="https://fortune.com/2018/06/05/ticketfly-hack-exposed-data/",
  disclosed="2018-06"),

 co("McDonald’s", "mcdonalds.com", ["McDonalds", "McDonald's Korea", "McDonald's Taiwan"],
  title="2021 theft of delivery customer data in South Korea and Taiwan", date="2021-06", timing_unclear=True,
  affected="Delivery customers and some employees in South Korea and Taiwan; no total given",
  categories=["Email addresses", "Phone numbers", "Delivery addresses", "Business information about US employees and restaurants"],
  description="In June 2021 McDonald’s said hackers had got into its systems and taken a small number of files, including personal data of delivery customers and some employees in South Korea and Taiwan. It said no payment details were taken and no US customer data was involved.",
  source_name="CNBC", source_url="https://www.cnbc.com/2021/06/11/mcdonalds-says-south-korea-and-taiwan-operations-hacked.html",
  disclosed="2021-06"),

 co("Welltok", "welltok.com", ["Virgin Pulse", "Personify Health"],
  title="2023 theft through the MOVEit file transfer flaw", date="2023-05", timing_unclear=True,
  affected="8,493,379 people in the US",
  categories=["Names", "Contact details", "Dates of birth", "Social Security numbers (some people)", "Medical diagnoses and health insurance information (some people)"],
  description="In 2023 the Clop ransomware gang used a flaw in MOVEit Transfer, file-sharing software used by Welltok, a US company that runs patient communication for health plans and hospitals, to take patient data. Welltok notified about 8.5 million people, members of clients such as Corewell Health, Sutter Health and Stanford Health Care plans.",
  source_name="GovInfoSecurity", source_url="https://www.govinfosecurity.com/welltoks-moveit-hack-affects-nearly-85-million-so-far-a-23693",
  disclosed="2023-11"),

 co("Shell", "shell.com", ["Royal Dutch Shell", "Shell plc", "BG Group"],
  title="2023 theft of employee data through MOVEit", date="2023-05", timing_unclear=True,
  affected="Some employees, mostly former BG Group staff; no total given",
  categories=["Employee personal data"],
  description="In 2023 the Clop ransomware gang used a flaw in MOVEit Transfer to take data from a Shell system, mostly about employees of BG Group, a company Shell bought in 2016. Shell confirmed it after Clop published the data, and warned staff of a risk of identity theft and phishing.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/shell-confirms-moveit-related-breach-after-ransomware-group-leaks-data/",
  disclosed="2023-07"),

 dict(co("Estée Lauder", "elcompanies.com", ["Estee Lauder", "The Estée Lauder Companies", "Clinique", "MAC Cosmetics"],
  title="2023 cyber attack on a beauty company", date="2023-07",
  affected="Estée Lauder gave no total",
  categories=["Names", "Home addresses", "Driver’s licence numbers", "Social Security numbers"],
  description="In July 2023 Estée Lauder found an intruder in some of its systems, took systems offline and said the attacker had obtained some data. Two ransomware groups claimed the attack. A later notice said files sent through MOVEit Transfer in late May 2023 were taken, with names, addresses, licence and Social Security numbers.",
  source_name="The Estée Lauder Companies", source_url="https://www.elcompanies.com/en/news-and-media/newsroom/press-releases/2023/07-19-2023-024305426",
  statement={"title": "The Estée Lauder Companies Inc. Provides Information on Cybersecurity Incident", "url": "https://www.elcompanies.com/en/news-and-media/newsroom/press-releases/2023/07-19-2023-024305426"},
  disclosed="2023-07"), domains=["esteelauder.com"]),

 co("Salesloft", "salesloft.com", ["Drift", "Salesloft Drift"],
  title="2025 theft of access tokens from the Drift chat app", date="2025-03",
  affected="More than 700 organisations that connected Drift to other services",
  categories=["Login tokens that connected Drift to customers’ Salesforce and other accounts", "Customer business records, contacts and support cases (from those accounts)"],
  description="From March to June 2025 an attacker was in Salesloft’s GitHub account and then stole login tokens from Drift, its chat app. In August 2025 they used the tokens to pull data from the Salesforce accounts of hundreds of Drift customers, including large tech and security companies. Salesloft took Drift offline and all tokens were revoked.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2025/09/08/salesloft-says-drift-customer-data-thefts-linked-to-march-github-account-hack/",
  disclosed="2025-08"),

 co("Avis", "avis.com", ["Avis Budget Group", "Avis Car Rental"],
  title="2024 theft of car rental customer data", date="2024-08",
  affected="299,006 people",
  categories=["Names", "Contact details", "Dates of birth", "Driver’s licence numbers", "Payment card numbers"],
  description="Between 3 and 6 August 2024 someone got into a business application at Avis, the car rental company, and took customer data. Avis notified 299,006 people in September and offered a year of credit monitoring.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2024/09/09/thousands-of-avis-car-rental-customers-had-personal-data-stolen-in-cyberattack/",
  disclosed="2024-09"),

 co("Grubhub", "grubhub.com", [],
  title="2025 data theft through a support contractor’s account", date="2025-01", timing_unclear=True,
  affected="Some diners, drivers and restaurants; no total given",
  categories=["Names", "Email addresses", "Phone numbers", "Partial payment card numbers (some campus diners)", "Hashed passwords (some older accounts)"],
  description="In February 2025 Grubhub, the US food delivery service, said an attacker had used an account belonging to a contractor that provided customer support to get contact details of some diners, drivers and restaurants. Grubhub cut off the contractor and reset affected passwords.",
  source_name="The Register", source_url="https://www.theregister.com/2025/02/04/grubhub_data_incident/",
  disclosed="2025-02"),

 co("Shopify", "shopify.com", [],
  title="2020 theft of shop customer records by two support staff", date="2020-09",
  affected="Customers of fewer than 200 shops",
  categories=["Names", "Email addresses", "Home addresses", "Order details"],
  description="In September 2020 Shopify said two members of its support team had tried to take customer transaction records from fewer than 200 of the shops that use its platform. Shopify fired them, worked with the FBI and said payment card details were not targeted.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/shopify-discloses-insider-threat-incident/",
  disclosed="2020-09"),

 co("Fidelity Investments", "fidelity.com", ["Fidelity", "FMR"],
  title="2024 theft of customer data using two new accounts", date="2024-08",
  affected="77,099 people",
  categories=["Names", "Social Security numbers", "Driver’s licence numbers"],
  description="Between 17 and 19 August 2024 someone used two customer accounts they had just opened at Fidelity Investments to pull personal data of other people from its systems. Fidelity cut off the access, said no customer accounts were taken over and offered two years of credit monitoring.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/fidelity-investments-data-breach-impacts-77000-customers/",
  disclosed="2024-10"),

 co("LexisNexis Risk Solutions", "lexisnexis.com", ["LexisNexis", "RELX"],
  title="2024 theft of data broker records from a code platform", date="2024-12",
  affected="364,333 people",
  categories=["Names", "Dates of birth", "Social Security numbers", "Phone numbers", "Home addresses", "Email addresses", "Driver’s licence numbers"],
  description="On 25 December 2024 someone took personal data from LexisNexis Risk Solutions, a large data broker, through an account on GitHub, the code hosting service. The company only found out in April 2025, when the person contacted it. It said its own systems and products were not compromised. LexisNexis Risk Solutions also owns ChoicePoint, which had a major breach in 2004.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/364000-impacted-by-data-breach-at-lexisnexis-risk-solutions/",
  disclosed="2025-05"),

 co("Mastercard", "mastercard.com", ["Mastercard Priceless Specials"],
  title="2019 leak from a German loyalty programme", date="2019-08",
  affected="About 90,000 members in Germany",
  categories=["Names", "Email addresses", "Phone numbers", "IP addresses", "Payment card numbers"],
  description="In August 2019 personal data of about 90,000 members of Mastercard’s Priceless Specials loyalty programme in Germany, run by a third-party company, was spread online. Mastercard said its payment network was not involved and no expiry dates, security codes or passwords were published. It shut the programme down and told German and Belgian regulators.",
  source_name="Security Affairs", source_url="https://securityaffairs.com/90286/data-breach/mastercard-priceless-specials-loyalty-data-breach.html",
  disclosed="2019-08"),

 co("CommonSpirit Health", "commonspirit.org", ["CommonSpirit", "Dignity Health", "CHI Health", "Virginia Mason Franciscan Health"],
  title="2022 ransomware attack on a hospital system", date="2022-09",
  affected="623,774 people",
  categories=["Names", "Home addresses", "Dates of birth", "Phone numbers", "Internal patient ID numbers"],
  description="From September to October 2022 a ransomware attack hit CommonSpirit Health, one of the largest US hospital groups, disrupting electronic health records and appointments at many hospitals for weeks. Attackers took personal data of 623,774 people.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2022/12/09/commonspirit-health-ransomware-attack-exposed-patient-data",
  disclosed="2022-12"),

 co("Iberia", "iberia.com", ["Iberia Airlines", "Iberia Club"],
  title="2025 theft of customer data from a supplier", date="2025-11", timing_unclear=True,
  affected="Iberia gave no total",
  categories=["Names", "Email addresses", "Iberia Club loyalty numbers"],
  description="In November 2025 the Spanish airline Iberia told customers that one of its suppliers had been hacked and some customer data taken. It said no passwords or full card details were exposed, told the authorities and advised customers to watch out for suspicious emails.",
  source_name="Security Affairs", source_url="https://securityaffairs.com/184985/data-breach/iberia-discloses-security-incident-tied-to-supplier-breach.html",
  disclosed="2025-11"),

 co("Endesa", "endesa.com", ["Energía XXI"],
  title="2026 theft of energy customer data", date="2026-01", timing_unclear=True,
  affected="Endesa gave no total",
  categories=["Names", "Contact details", "National ID numbers", "Energy contract details", "Bank account numbers (some customers)"],
  description="In January 2026 Endesa, one of Spain’s largest energy companies, said someone had got into personal data linked to customers’ energy contracts, in some cases including bank account numbers. It said passwords were not affected and it had seen no misuse. A hacker claimed to have taken about 1TB of data.",
  source_name="The Register", source_url="https://www.theregister.com/2026/01/14/endesa_breach/",
  disclosed="2026-01"),

 co("Toll Group", "tollgroup.com", ["Toll"],
  title="2020 ransomware attack that stole employee data", date="2020-05",
  affected="Some current and former employees, and commercial customer agreements",
  categories=["Names", "Ages", "Home addresses", "Salary and pay details", "Tax file numbers"],
  description="In May 2020 the Australian logistics company Toll Group was hit by ransomware for the second time that year. Attackers took data from a corporate server, including personal details of some current and former staff and agreements with business customers. Toll refused to pay and the data was later published online.",
  source_name="iTnews", source_url="https://www.itnews.com.au/news/toll-groups-corporate-data-stolen-by-attackers-548033",
  disclosed="2020-05"),

 co("Ticketek", "ticketek.com.au", ["TEG", "Ticketek Australia"],
  title="2024 theft of account holder data from a cloud supplier", date="2024-05", timing_unclear=True,
  affected="Ticketek gave no total",
  categories=["Names", "Dates of birth", "Email addresses"],
  description="In May 2024 Ticketek, a large Australian ticket seller, said account holder data stored on a global third-party cloud platform had been accessed. It said no passwords or payment details were compromised, got a court order to stop anyone publishing the data and warned customers about scam messages.",
  source_name="TEG (Ticketek’s parent company)", source_url="https://www.teg.com.au/statement-regarding-ticketek-cyber-incident/",
  statement={"title": "Update Regarding Ticketek Cyber Incident", "url": "https://www.teg.com.au/statement-regarding-ticketek-cyber-incident/"},
  disclosed="2024-05"),

 co("Malaysia Airlines", "malaysiaairlines.com", ["Enrich", "Malaysia Aviation Group"],
  title="Frequent flyer data exposed at a supplier for nine years", date="2010-03",
  affected="Enrich frequent flyer members; no total given",
  categories=["Names", "Dates of birth", "Gender", "Contact details", "Frequent flyer numbers and status"],
  description="In March 2021 Malaysia Airlines told members of its Enrich frequent flyer programme that personal data from March 2010 to June 2019 had been exposed at an IT supplier. It said no itineraries, bookings, ID or card details or passwords were affected, but advised members to change their passwords.",
  source_name="The Star (Malaysia)", source_url="https://www.thestar.com.my/news/nation/2021/03/02/malaysia-airlines-enrich-members-advised-to-take-precautions-after-data-security-incident",
  disclosed="2021-03"),

 co("Air New Zealand", "airnewzealand.co.nz", ["Air NZ", "Airpoints"],
  title="2021 frequent flyer data taken in the SITA breach", date="2021-02",
  affected="A small subset of Airpoints members",
  categories=["Names", "Frequent flyer tier status", "Frequent flyer membership numbers"],
  description="In February 2021 a cyber attack on SITA, an IT company that handles passenger data for many airlines, exposed basic frequent flyer details shared through the Star Alliance network. Air New Zealand told affected Airpoints members and said no passwords, card details or other personal data were involved.",
  source_name="RNZ", source_url="https://www.rnz.co.nz/news/national/437766/data-hack-affects-air-new-zealand-airpoints-members",
  disclosed="2021-03"),

 co("Deloitte", "deloitte.com", ["Deloitte Touche Tohmatsu"],
  title="2017 hack of the firm’s email system", date="2016-10", timing_unclear=True,
  affected="A small number of clients, Deloitte said",
  categories=["Emails and attachments in Deloitte’s email system", "Client information in emails (a small number of clients)"],
  description="In September 2017 The Guardian reported that hackers had got into Deloitte’s cloud-based email system, possibly from late 2016. Deloitte confirmed a cyber attack affecting a small number of clients, said client data on its other systems was not involved and that it had contacted the clients affected.",
  source_name="Deloitte", source_url="https://www2.deloitte.com/cy/en/pages/about-deloitte/articles/deloitte-statement-cyber-incident.html",
  statement={"title": "Deloitte Statement on Cyber Incident", "url": "https://www2.deloitte.com/cy/en/pages/about-deloitte/articles/deloitte-statement-cyber-incident.html"},
  disclosed="2017-09"),

 dict(co("Domino’s Pizza", "dominos.com", ["Dominos", "Domino's France", "Domino's Belgium"],
  title="2014 theft of customer data in France and Belgium", date="2014-06",
  affected="About 600,000 customers in France and Belgium",
  categories=["Names", "Home addresses", "Phone numbers", "Email addresses", "Passwords (weakly hashed)", "Delivery instructions"],
  description="In June 2014 a hacking group called Rex Mundi stole customer data from Domino’s Pizza websites in France and Belgium and demanded a ransom of about €30,000. Domino’s refused to pay, told customers to change their passwords and said no other countries were affected.",
  source_name="NBC News", source_url="https://www.nbcnews.com/tech/security/hackers-steal-dominos-pizza-customer-data-europe-seek-ransom-n132591",
  disclosed="2014-06"), domains=["dominos.fr", "dominos.be"]),

 co("Henry Schein", "henryschein.com", [],
  title="2023 ransomware attacks on a dental and medical supplier", date="2023-09",
  affected="166,432 people",
  categories=["Names", "Social Security numbers", "Other personal information"],
  description="In September and October 2023 the BlackCat ransomware gang attacked Henry Schein, a large supplier to dentists and doctors, twice, disrupting its online ordering. Henry Schein only started notifying people in October 2024, and later raised the count from 29,112 to 166,432 people.",
  source_name="TechRadar", source_url="https://www.techradar.com/pro/security/healthcare-giant-henry-schein-reveals-data-breach-following-major-ransomware-attack",
  disclosed="2023-10"),

 co("Codecov", "codecov.io", ["Sentry"],
  title="2021 tampering with a code testing tool to steal secrets", date="2021-01",
  affected="Codecov customers who used its Bash Uploader",
  categories=["Customers’ passwords, access tokens and keys in their build environments"],
  description="From 31 January 2021 an attacker secretly changed Codecov’s Bash Uploader, a script many developers ran in their build pipelines, so that it sent their credentials, tokens and keys to the attacker. Codecov found it on 1 April and told customers to change all secrets that the script could have read. Companies such as Mercari and HashiCorp were affected.",
  source_name="Codecov", source_url="https://about.codecov.io/security-update/",
  statement={"title": "Security update", "url": "https://about.codecov.io/security-update/"},
  disclosed="2021-04"),

 co("Heroku", "heroku.com", ["Salesforce Heroku"],
  title="2022 theft of GitHub access tokens and passwords", date="2022-04",
  affected="Heroku customers who connected GitHub; all users had passwords reset",
  categories=["GitHub login access tokens", "Customer account passwords (hashed and salted)"],
  description="On 7 April 2022 an attacker got into a Heroku database and downloaded customers’ GitHub access tokens, which they used to read private code repositories of some organisations. Heroku, owned by Salesforce, revoked the tokens and later found the attacker had also reached hashed customer passwords, so it reset every user’s password.",
  source_name="Heroku", source_url="https://status.heroku.com/incidents/2413",
  statement={"title": "Heroku Security Notification", "url": "https://status.heroku.com/incidents/2413"},
  disclosed="2022-04"),

 co("Tumblr", "tumblr.com", [],
  title="2013 theft of user emails and passwords", date="2013-02",
  affected="About 65 million accounts",
  categories=["Email addresses", "Passwords (hashed and salted)"],
  description="In May 2016 Tumblr said it had just learned that email addresses and hashed passwords of some users had been taken in 2013, before Yahoo bought it, and asked affected users to change their passwords. It didn’t give a number; the data later offered for sale held about 65 million accounts.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/65-million-users-affected-tumblr-breach/",
  disclosed="2016-05"),

 co("Last.fm", "last.fm", ["Lastfm"],
  title="2012 theft of user passwords", date="2012-03",
  affected="About 43 million accounts",
  categories=["Usernames", "Email addresses", "Passwords (weakly hashed)"],
  description="In 2012 the music service Last.fm told users that passwords had leaked and asked them to change them. In 2016 the full data was published, showing that about 43 million accounts were taken and that passwords were stored with weak, unsalted hashing that is easy to crack.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/43-million-lastfm-accounts-stolen-2012-breach/",
  disclosed="2012-06"),
 co("Kettering Health", "ketteringhealth.org", [],
  title="2025 ransomware attack on a hospital network", date="2025-04",
  affected="Kettering Health has not given a final total",
  categories=["Names", "Social Security numbers", "Medical information", "Billing information"],
  description="Ransomware attackers from the Interlock group were inside Kettering Health’s network in Ohio from 9 April to 20 May 2025, when they launched an attack that shut down its systems, including patient records, for weeks. Kettering later notified patients that names, Social Security numbers, medical and billing information had been taken.",
  source_name="Kettering Health", source_url="https://ketteringhealth.org/notice-of-privacy-incident/",
  statement={"title": "Notice of Privacy Incident", "url": "https://ketteringhealth.org/notice-of-privacy-incident/"},
  disclosed="2025-05"),
]
have = {c["name"].lower() for c in d["companies"]}
for c in new:
    assert c["name"].lower() not in have, "already in the database: " + c["name"]
d["companies"] += new
d["updated"] = "2026-12-06"
DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("added %d companies, now %d" % (len(new), len(d["companies"])))
