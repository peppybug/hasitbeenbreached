"""Batch 17 (December 2026): software supply-chain attacks, tech companies and games. Records cite a regulator, court or the company where
possible, otherwise an established news outlet reporting the company's own confirmation.

Run from the repository root:  python3 tools/batches/2026-12-batch-17.py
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
 co("SolarWinds", "solarwinds.com", ["SolarWinds Orion", "Sunburst"],
  title="2020 tampered Orion software update", date="2020-03",
  affected="About 18,000 customers installed the tampered update",
  categories=["Hidden backdoor in a software update", "Access to customer networks, emails and attachments"],
  description="Russian state hackers slipped a backdoor into updates of SolarWinds’ Orion network software, which customers installed from March 2020. About 18,000 organisations got the tampered update and the hackers went on to break into a smaller number of them, including US government agencies and tech companies. It came to light in December 2020.",
  source_name="US Securities and Exchange Commission", source_url="https://www.sec.gov/news/press-release/2023-227",
  disclosed="2020-12",
  outcomes=[{"kind": "investigation", "text": "The SEC charged SolarWinds and its security chief with misleading investors about its security.", "year": 2023},
            {"kind": "court", "text": "A federal judge threw out most of the SEC’s claims, and the SEC later dropped the rest of the case.", "year": 2024}]),

 co("Progress Software", "progress.com", ["MOVEit", "MOVEit Transfer"],
  title="2023 mass theft through the MOVEit file transfer tool", date="2023-05",
  affected="Thousands of organisations and tens of millions of people; Progress gave no total",
  categories=["Names", "Social Security numbers", "Bank account details", "Health information", "Driver’s license numbers", "Other files sent through MOVEit"],
  description="In late May 2023 the Cl0p ransomware gang used an unknown flaw in MOVEit Transfer, a file sharing tool made by Progress Software, to steal files from the organisations that used it. Victims included governments, banks, airlines, universities and payroll companies, and researchers counted more than 2,700 organisations and over 90 million people affected. Progress released fixes within days.",
  source_name="Progress Software", source_url="https://www.progress.com/security/moveit-transfer-and-moveit-cloud-vulnerability",
  statement={"title": "MOVEit Transfer and MOVEit Cloud Vulnerability", "url": "https://www.progress.com/security/moveit-transfer-and-moveit-cloud-vulnerability"},
  disclosed="2023-05",
  outcomes=[{"kind": "investigation", "text": "The US Securities and Exchange Commission closed its inquiry without taking action, Progress said.", "year": 2024}]),

 co("Kaseya", "kaseya.com", ["Kaseya VSA"],
  title="2021 REvil ransomware attack through Kaseya VSA", date="2021-07",
  affected="About 60 IT providers and up to 1,500 of their business customers",
  categories=["Encrypted business systems", "Remote management login access"],
  description="On 2 July 2021 the REvil ransomware gang used a flaw in Kaseya VSA, software that IT providers use to manage their clients’ computers, to push ransomware to those clients. Kaseya said about 60 providers and up to 1,500 businesses were hit, including a Swedish supermarket chain that had to close hundreds of stores. Kaseya got a decryption key three weeks later.",
  source_name="US Department of Justice", source_url="https://www.justice.gov/usao-ndtx/pr/sodinokibirevil-affiliate-sentenced-role-700m-ransomware-scheme",
  disclosed="2021-07",
  outcomes=[{"kind": "court", "text": "A Ukrainian REvil member behind the attack was sentenced to 13 years and 7 months in prison in the US.", "year": 2024}]),

 co("Accellion", "accellion.com", ["Kiteworks", "Accellion FTA"],
  title="2020 theft through the Accellion file transfer appliance", date="2020-12",
  affected="About 100 organisations using the old FTA product; tens of millions of people",
  categories=["Names", "Social Security numbers", "Bank account details", "Health information", "Other shared files"],
  description="From December 2020 criminals linked to the Cl0p gang used flaws in Accellion FTA, a 20-year-old file sharing appliance, to steal files from about 100 of its customers, including Kroger, Shell, the law firm Jones Day, universities and the Reserve Bank of New Zealand. Many victims were then sent extortion demands. Accellion, now Kiteworks, retired the product.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/accellion-reaches-81-million-settlement-over-fta-data-breach/",
  disclosed="2020-12",
  outcomes=[{"kind": "settlement", "text": "Accellion agreed to pay $8.1 million to settle a class action over the attacks.", "year": 2022}]),

 co("Mimecast", "mimecast.com", [],
  title="2020 theft of an email security certificate", date="2020-12",
  affected="About 3,600 customers used the affected certificate",
  categories=["Certificate key used to connect to Microsoft 365", "Encrypted customer login details"],
  description="The same Russian hackers behind the SolarWinds attack stole a certificate that Mimecast, an email security company, used to connect to customers’ Microsoft 365 accounts. Mimecast said about 3,600 customers used it and a small number were targeted, and that encrypted service account logins and some source code were also taken.",
  source_name="US Securities and Exchange Commission", source_url="https://www.sec.gov/newsroom/press-releases/2024-174",
  disclosed="2021-01",
  outcomes=[{"kind": "fine", "text": "Mimecast paid a $990,000 penalty to the SEC for playing down the attack to investors.", "year": 2024}]),

 co("Ubiquiti", "ui.com", ["Ubiquiti Networks", "UniFi"],
  title="2020 data theft and extortion by an employee", date="2020-12",
  affected="Ubiquiti gave no total; customers were told to reset passwords",
  categories=["Confidential company data", "Login access to cloud systems"],
  description="In December 2020 a senior Ubiquiti developer used his work access to copy gigabytes of confidential files, then posed as an anonymous hacker and demanded 50 bitcoin for their return. When Ubiquiti refused, he leaked some of the data and planted false news stories about the breach. Ubiquiti told customers to change their passwords.",
  source_name="US Attorney’s Office, Southern District of New York", source_url="https://www.justice.gov/usao-sdny/pr/former-employee-technology-company-sentenced-six-years-prison-stealing-confidential-data",
  disclosed="2021-01",
  outcomes=[{"kind": "court", "text": "The former employee was sentenced to six years in prison.", "year": 2023}]),

 co("Kronos", "ukg.com", ["UKG", "Ultimate Kronos Group", "Kronos Private Cloud"],
  title="2021 ransomware attack on a payroll and timesheet service", date="2021-12",
  affected="Employees of thousands of employers; UKG gave no total",
  categories=["Names", "Salary and timesheet information", "Some Social Security numbers"],
  description="On 11 December 2021 ransomware took down Kronos Private Cloud, which many employers, hospitals and cities used for timesheets and payroll. It was out for weeks, so many employers paid staff by hand and some got pay wrong. UKG, the owner, said some employee data was taken.",
  source_name="SHRM", source_url="https://www.shrm.org/topics-tools/news/technology/ukg-hack-disrupts-scheduling-payroll-thousands-employers",
  disclosed="2021-12"),

 co("Rackspace", "rackspace.com", ["Rackspace Technology"],
  title="2022 ransomware attack on hosted email", date="2022-12",
  affected="Hosted Exchange customers; mailboxes of 27 customers were accessed",
  categories=["Emails and attachments", "Email service outage"],
  description="On 2 December 2022 the Play ransomware gang broke into Rackspace’s Hosted Exchange email service through an unpatched flaw, taking email offline for thousands of small businesses. Rackspace said the attackers reached the mailboxes of 27 customers, and it shut the service down for good rather than restore it.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2023/01/06/rackspace-ransomware-data-exchange/",
  disclosed="2022-12"),

 co("Fortinet", "fortinet.com", [],
  title="2024 theft from a company file storage drive", date="2024-09",
  affected="Fewer than 0.3% of Fortinet’s customers",
  categories=["Customer business information"],
  description="In September 2024 someone got into a file storage drive that Fortinet, a security company, kept with a cloud provider, and downloaded a limited number of files with data on fewer than 0.3% of its customers. Fortinet said it saw no malicious activity against customers and contacted those affected.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2024/09/13/fortinet-confirms-customer-data-breach/",
  disclosed="2024-09"),

 co("Cognizant", "cognizant.com", [],
  title="2020 Maze ransomware attack", date="2020-04",
  affected="Some current and former employees; Cognizant gave no total",
  categories=["Names", "Social Security numbers", "Tax identification numbers", "Driver’s license numbers", "Passport numbers", "Bank account details"],
  description="In April 2020 the Maze ransomware gang hit Cognizant, one of the largest IT services companies, disrupting work for clients. Cognizant later told employees that personal data, including Social Security numbers and bank details, had been taken, and put the cost of the attack at $50 to $70 million.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/cognizant-says-data-was-stolen-april-ransomware-attack/",
  disclosed="2020-04"),

 co("Infosys McCamish Systems", "infosysmccamish.com", ["Infosys McCamish", "Infosys"],
  title="2023 LockBit attack on an insurance and banking service provider", date="2023-11",
  affected="About 6.08 million people, including about 57,000 Bank of America customers",
  categories=["Names", "Social Security numbers", "Bank account details", "Payment card numbers", "Medical information", "Dates of birth"],
  description="In November 2023 the LockBit ransomware gang got into Infosys McCamish Systems, which runs insurance and deferred compensation accounts for companies such as Bank of America. It later notified about 6.08 million people that their personal data had been taken.",
  source_name="Security Affairs", source_url="https://securityaffairs.com/165015/data-breach/infosys-mccamish-systems-data-breach-lockbit.html",
  disclosed="2024-02",
  outcomes=[{"kind": "settlement", "text": "Infosys agreed to pay $17.5 million to settle class actions over the attack.", "year": 2024}]),

 co("CDK Global", "cdkglobal.com", ["CDK"],
  title="2024 ransomware attack on car dealer software", date="2024-06",
  affected="About 15,000 car dealerships; CDK gave no total for customers",
  categories=["Car dealership systems outage", "Customer home addresses and car purchase details"],
  description="On 18 and 19 June 2024 ransomware hit CDK Global, whose software runs sales, financing and repairs at about 15,000 car dealerships in North America. Dealers went back to paper for about two weeks, and several large dealer groups said customer data may have been exposed.",
  source_name="BleepingComputer", source_url="https://www.bleepingcomputer.com/news/security/cdk-global-cyberattack-impacts-thousands-of-us-car-dealerships/",
  disclosed="2024-06"),

 co("ASUS", "asus.com", ["Asus", "ASUS Live Update"],
  title="2018 tampered ASUS Live Update tool", date="2018-06",
  affected="ASUS gave no total; Kaspersky estimated over a million computers got the tampered update, and about 600 were targeted",
  categories=["Hidden backdoor in a software update"],
  description="Between June and November 2018 hackers got into ASUS’s update servers and pushed a backdoored version of its Live Update tool, signed with ASUS’s own certificate. Kaspersky estimated it reached over a million computers, but it only activated on about 600 chosen machines. ASUS fixed the tool and released a checker in March 2019.",
  source_name="ASUS", source_url="https://www.asus.com/news/hqfgvuyz6uyayje1/",
  statement={"title": "ASUS response to the recent media reports regarding ASUS Live Update tool attack by APT groups", "url": "https://www.asus.com/news/hqfgvuyz6uyayje1/"},
  disclosed="2019-03"),

 co("CCleaner", "ccleaner.com", ["Piriform", "Avast"],
  title="2017 tampered CCleaner download", date="2017-08",
  affected="About 2.27 million computers got the tampered version",
  categories=["Hidden backdoor in a software update", "Computer and network details"],
  description="For a month from August 2017 the official download of CCleaner, a popular PC clean-up tool owned by Avast, carried hidden malware after hackers broke into its maker Piriform. About 2.27 million people installed it, and the attackers sent a second stage only to about 40 computers at tech companies.",
  source_name="Avast", source_url="https://blog.avast.com/update-to-the-ccleaner-5.33.6162-security-incident",
  statement={"title": "Update to the CCleaner 5.33.6162 security incident", "url": "https://blog.avast.com/update-to-the-ccleaner-5.33.6162-security-incident"},
  disclosed="2017-09"),

 co("Garmin", "garmin.com", ["Garmin Connect"],
  title="2020 WastedLocker ransomware outage", date="2020-07",
  affected="Garmin Connect users worldwide; Garmin said no customer data was accessed",
  categories=["Service outage"],
  description="On 23 July 2020 ransomware encrypted Garmin’s systems, taking its Garmin Connect fitness app, call centres and flight planning services for pilots offline for several days. Garmin said it had no sign that customer data, payment details or fitness data was accessed or stolen.",
  source_name="Garmin", source_url="https://www.garmin.com/en-US/newsroom/press-release/uncategorized/2020-garmin-issues-statement-on-recent-outage/",
  statement={"title": "Garmin issues statement on recent outage", "url": "https://www.garmin.com/en-US/newsroom/press-release/uncategorized/2020-garmin-issues-statement-on-recent-outage/"},
  disclosed="2020-07"),

 co("Exactis", "exactis.com", [],
  title="2018 marketing database left open online", date="2018-06", timing_unclear=True,
  affected="About 340 million records: about 230 million on consumers and 110 million on businesses",
  categories=["Names", "Home addresses", "Phone numbers", "Email addresses", "Household details such as children, interests and habits"],
  description="In June 2018 a security researcher found that Exactis, a small marketing data company in Florida, had left a database with about 340 million records open on the internet without a password. It held detailed profiles of US adults and businesses, though no card or Social Security numbers. Exactis then secured it.",
  source_name="Wired", source_url="https://www.wired.com/story/exactis-database-leak-340-million-records/",
  disclosed="2018-06"),

 co("Gravy Analytics", "gravyanalytics.com", ["Unacast", "Venntel"],
  title="2025 theft of phone location data", date="2025-01",
  affected="Location data from millions of phones; no total given",
  categories=["Precise phone location history", "Advertising IDs", "Apps used"],
  description="In January 2025 hackers got into Gravy Analytics, a location data broker owned by Unacast, through a stolen access key and posted samples of phone location data gathered through ordinary apps and games. Unacast reported the breach to the Norwegian data protection authority.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2025/01/13/gravy-analytics-data-broker-breach-trove-of-location-data-threatens-privacy-millions/",
  disclosed="2025-01",
  outcomes=[{"kind": "order", "text": "Weeks before, the US Federal Trade Commission had ordered Gravy and its Venntel unit to stop selling location data about sensitive places.", "year": 2024}]),

 co("1Health.io", "1health.io", ["Vitagene"],
  title="Genetic test results left in public storage", date="2019-07", timing_unclear=True,
  affected="About 2,400 customers’ reports, and raw data of others",
  categories=["Genetic data", "Health reports", "Names"],
  description="The US Federal Trade Commission found that 1Health.io, which sold Vitagene DNA tests, kept customers’ health reports and raw genetic data in online storage that anyone could open, despite promising to protect it, and changed its privacy policy without asking customers.",
  source_name="US Federal Trade Commission", source_url="https://www.ftc.gov/news-events/news/press-releases/2023/06/ftc-says-genetic-testing-company-1health-failed-protect-privacy-security-dna-data-unfairly-changed",
  disclosed="2019-07",
  outcomes=[{"kind": "order", "text": "1Health.io paid $75,000 and was ordered to improve its security and delete data.", "year": 2023}]),

 co("Kroll", "kroll.com", [],
  title="2023 SIM swap on an employee’s phone", date="2023-08",
  affected="Creditors of the bankrupt FTX, BlockFi and Genesis crypto firms; no total given",
  categories=["Names", "Home addresses", "Email addresses", "Phone numbers", "Crypto claim amounts"],
  description="On 19 August 2023 a criminal got T-Mobile to move a Kroll employee’s phone number to their own SIM card, then used it to reach files Kroll held as claims agent in the FTX, BlockFi and Genesis bankruptcies. Kroll warned creditors to expect phishing emails aimed at stealing their crypto.",
  source_name="Kroll", source_url="https://www.kroll.com/en/about-us/news/security-incident",
  statement={"title": "Kroll employee SIM swap attack", "url": "https://www.kroll.com/en/about-us/news/security-incident"},
  disclosed="2023-08"),

 co("Rockstar Games", "rockstargames.com", ["Take-Two Interactive", "GTA"],
  title="2022 theft and leak of Grand Theft Auto VI footage", date="2022-09",
  affected="No player data, Rockstar said",
  categories=["Confidential game footage and source code"],
  description="In September 2022 a teenage member of the Lapsus$ group got into Rockstar Games’ internal Slack and leaked about 90 videos of the unreleased Grand Theft Auto VI. Rockstar confirmed the theft and said it did not expect lasting effects on its games.",
  source_name="NBC News", source_url="https://www.nbcnews.com/tech/security/hacker-leaks-videos-rockstar-games-upcoming-grand-theft-auto-vi-rcna48324",
  disclosed="2022-09",
  outcomes=[{"kind": "court", "text": "A UK court ordered the hacker to be detained in a secure hospital.", "year": 2023}]),

 co("Electronic Arts", "ea.com", ["EA", "EA Sports"],
  title="2021 theft of game source code", date="2021-06",
  affected="No player data, EA said",
  categories=["Game source code and tools"],
  description="In June 2021 hackers bought a stolen login cookie for EA’s Slack, tricked IT staff into giving them access, and took about 780GB of data, including source code for FIFA 21 and the Frostbite game engine. EA said no player data was taken.",
  source_name="Video Games Chronicle", source_url="https://www.videogameschronicle.com/news/ea-confirms-hackers-have-stolen-source-code-for-fifa-21-and-the-frostbite-engine/",
  disclosed="2021-06"),

 co("Bandai Namco", "bandainamco.co.jp", ["Bandai Namco Entertainment"],
  title="2022 ransomware attack", date="2022-07",
  affected="Bandai Namco gave no total",
  categories=["Customer information in its Asian systems"],
  description="In July 2022 Bandai Namco, the Japanese maker of Pac-Man and Tekken, confirmed that someone had got into systems of several group companies in Asia outside Japan, and that customer information may have been exposed. The ALPHV ransomware gang claimed the attack.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/japanese-video-game-publisher-bandai-namco-confirms-cyberattack/",
  disclosed="2022-07"),

 co("Insomniac Games", "insomniac.games", [],
  title="2023 Rhysida ransomware leak", date="2023-11",
  affected="Current and former employees; no player data",
  categories=["Names", "Passport scans", "Driver’s licenses", "Employment records", "Unreleased game plans"],
  description="In December 2023 the Rhysida ransomware gang leaked more than a million files stolen from Insomniac Games, the Sony studio behind Marvel’s Spider-Man, including plans for its Wolverine game and employees’ passports and HR files. Sony notified affected staff.",
  source_name="Engadget", source_url="https://www.engadget.com/insomniac-says-its-saddened-and-angered-by-massive-leak-of-13-million-files-172822264.html",
  disclosed="2023-12"),

 co("Neopets", "neopets.com", [],
  title="2022 theft of account data", date="2021-01",
  affected="Neopets gave no total; the seller claimed about 69 million accounts",
  categories=["Usernames", "Email addresses", "Passwords", "Dates of birth", "IP addresses", "Gender and country"],
  description="In July 2022 Neopets, the virtual pet game, said a hacker had been inside its systems from January 2021 to July 2022 and had taken account data, including passwords. The hacker who sold the data claimed it covered about 69 million accounts. Neopets made everyone reset their password.",
  source_name="BleepingComputer", source_url="https://www.bleepingcomputer.com/news/security/neopets-says-hackers-had-access-to-its-systems-for-18-months/",
  disclosed="2022-07"),

 co("Wattpad", "wattpad.com", [],
  title="2020 theft of reader accounts", date="2020-06",
  affected="Wattpad gave no total; the leaked database held about 268 million email addresses",
  categories=["Usernames", "Email addresses", "Passwords (hashed)", "IP addresses", "Dates of birth"],
  description="In July 2020 Wattpad, the online story site, said someone had got unauthorised access to some user data. A database of about 268 million email addresses with hashed passwords was sold and then shared on hacking forums. Wattpad said no financial data, phone numbers or messages were taken. Wattpad reset passwords.",
  source_name="BleepingComputer", source_url="https://www.bleepingcomputer.com/news/security/wattpad-data-breach-exposes-account-info-for-millions-of-users/",
  disclosed="2020-07"),

 co("ParkMobile", "parkmobile.io", [],
  title="2021 theft of parking app accounts", date="2021-03",
  affected="About 21 million accounts",
  categories=["Email addresses", "Phone numbers", "License plate numbers", "Passwords (hashed)", "Some mailing addresses"],
  description="In March 2021 ParkMobile, a US parking payment app, said someone had used a flaw in third-party software to take account data, including license plates and hashed passwords. It said card numbers were not taken. The data on about 21 million users later circulated online.",
  source_name="KrebsOnSecurity", source_url="https://krebsonsecurity.com/2021/04/parkmobile-breach-exposes-license-plate-data-mobile-numbers-of-21m-users/",
  disclosed="2021-03"),

 co("Houzz", "houzz.com", [],
  title="2018 theft of user data", date="2018-12", timing_unclear=True,
  affected="Houzz gave no total",
  categories=["Usernames", "Email addresses", "Passwords (hashed and salted)", "IP addresses", "Public profile details"],
  description="In February 2019 Houzz, the home design site, said someone had taken a file with user data, including hashed passwords and internal account details. It said no card numbers were involved and asked some users to reset their passwords.",
  source_name="Security Affairs", source_url="https://securityaffairs.com/80583/data-breach/houzz-data-breach.html",
  disclosed="2019-02"),

 co("LivingSocial", "livingsocial.com", ["Groupon"],
  title="2013 theft of daily deals accounts", date="2013-04",
  affected="More than 50 million customers",
  categories=["Names", "Email addresses", "Dates of birth (some)", "Passwords (hashed and salted)"],
  description="In April 2013 LivingSocial, the daily deals site, said a cyberattack had exposed data on more than 50 million customers, including names, email addresses, some dates of birth and hashed passwords. It reset everyone’s password and said its card database was not accessed. Groupon bought LivingSocial in 2016.",
  source_name="The Next Web", source_url="https://thenextweb.com/news/livingsocial-hacked",
  disclosed="2013-04"),

 co("Edmodo", "edmodo.com", [],
  title="2017 theft of education site accounts", date="2017-05",
  affected="Edmodo gave no total; the seller claimed about 77 million accounts",
  categories=["Usernames", "Email addresses", "Passwords (hashed and salted)"],
  description="In May 2017 Edmodo, a school social network used by teachers and pupils, confirmed that someone had taken user account data, after about 77 million records were offered for sale. It said passwords were hashed and salted and reset them. Edmodo shut down in 2022.",
  source_name="Vice", source_url="https://www.vice.com/en/article/hacker-steals-millions-of-user-account-details-from-education-platform-edmodo/",
  disclosed="2017-05",
  outcomes=[{"kind": "order", "text": "The US Federal Trade Commission ordered Edmodo to stop collecting children’s data for ads, over a separate case.", "year": 2023}]),

 co("Apollo.io", "apollo.io", ["Apollo"],
  title="2018 theft of a sales contact database", date="2018-07", timing_unclear=True,
  affected="About 212 million contact listings, with about 126 million unique email addresses",
  categories=["Names", "Work email addresses", "Job titles", "Phone numbers", "Company details"],
  description="In 2018 Apollo, a sales prospecting company, told customers that someone had got into its systems and taken its database of business contacts, about 212 million listings in all, as well as some customers’ imported contacts. It said no payment details or Social Security numbers were taken.",
  source_name="Wired", source_url="https://www.wired.com/story/apollo-breach-linkedin-salesforce-data/",
  disclosed="2018-10"),
]
have = {c["name"].lower() for c in d["companies"]}
for c in new:
    assert c["name"].lower() not in have, "already in the database: " + c["name"]
d["companies"] += new
d["updated"] = "2026-12-07"
DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("added %d companies, now %d" % (len(new), len(d["companies"])))
