"""Batch 13 (December 2026): regulator cases (FTC, SEC, Irish and French data protection authorities, Italy's
Garante) and company-confirmed breaches at well-known brands.

Run from the repository root:  python3 tools/batches/2026-12-batch-13.py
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

FTC = "US Federal Trade Commission"
DPC = "Data Protection Commission (Ireland)"

new = [
 co("ChoicePoint", "choicepoint.com", ["ChoicePoint Inc", "LexisNexis Risk Solutions"],
  title="Records sold to identity thieves posing as businesses", date="2004", timing_unclear=True,
  affected="More than 163,000 people",
  categories=["Names", "Social Security numbers", "Credit reports and financial records"],
  description="ChoicePoint, a US data broker, sold personal records of more than 163,000 people to identity thieves who had set up accounts while posing as legitimate businesses. At least 800 cases of identity theft followed. In 2006 it paid the FTC a $10 million civil penalty, then the largest in the FTC’s history, plus $5 million for victims. In 2009 it paid $275,000 more for failing to keep up the required security programme. ChoicePoint is now part of LexisNexis Risk Solutions.",
  source_name=FTC, source_url="https://www.ftc.gov/news-events/press-releases/2006/01/choicepoint-settles-data-security-breach-charges-pay-10-million",
  disclosed="2005-02",
  outcomes=[{"kind": "fine", "text": "$10 million civil penalty and $5 million for victims", "year": 2006},
            {"kind": "order", "text": "Paid $275,000 more for breaking the FTC order", "year": 2009}]),

 co("Global Tel*Link", "gtl.net", ["GTL", "ViaPath Technologies", "ViaPath", "TouchPay"],
  title="Unsecured test copy of prison phone customers’ data", date="2020-08",
  affected="About 650,000 people",
  categories=["Names", "Phone numbers", "Home addresses", "Email addresses", "Dates of birth", "Social Security numbers (some people)", "Passwords (some people)"],
  description="Global Tel*Link, which provides phone and video calls to people in US prisons and their families, copied real customer data into a cloud test environment without protecting it. In 2020 the data was found exposed online. The FTC says the company waited about nine months to tell people. Its 2024 order requires a full security programme and prompt breach notices.",
  source_name=FTC, source_url="https://www.ftc.gov/news-events/news/press-releases/2023/11/ftc-takes-action-against-global-tellink-corp-failing-adequately-secure-data-notify-consumers-after",
  disclosed="2021-05",
  outcomes=[{"kind": "order", "text": "FTC order requiring a security programme and timely breach notices", "year": 2024}]),

 co("Illuminate Education", "illuminateed.com", ["Illuminate"],
  title="Hacker took millions of student records", date="2021-12",
  affected="About 10.1 million students",
  categories=["Names", "Email addresses", "Mailing addresses", "Dates of birth", "Student records", "Health-related information"],
  description="In December 2021 a hacker used the login of a former employee to get into Illuminate Education’s cloud databases and took data on about 10.1 million US students, including health-related details. The FTC says some school districts weren’t told for nearly two years. Its 2026 order bans Illuminate from misrepresenting its security and how quickly it notifies schools and students.",
  source_name=FTC, source_url="https://www.ftc.gov/news-events/news/press-releases/2026/06/ftc-gives-final-approval-order-against-illuminate-settling-allegations-it-failed-secure-students",
  disclosed="2022-03",
  outcomes=[{"kind": "order", "text": "FTC order on security and breach notification", "year": 2026}]),

 co("Cerebral", "cerebral.com", ["Cerebral Inc"],
  title="Mental health data shared through tracking tools", date="2019", timing_unclear=True,
  affected="Nearly 3.2 million people",
  categories=["Names", "Contact details", "Dates of birth", "Mental health answers and treatment information", "Insurance information"],
  description="Cerebral, a US online mental health service, put tracking tools on its website and apps that sent sensitive health information of nearly 3.2 million people to companies such as LinkedIn, Snapchat and TikTok, for advertising. The FTC also called its security “sloppy”: for example, former staff kept access to patient records. In 2024 Cerebral agreed to pay more than $7 million and is banned from using health data for most advertising.",
  source_name=FTC, source_url="https://www.ftc.gov/news-events/news/press-releases/2024/04/proposed-ftc-order-will-prohibit-telehealth-firm-cerebral-using-or-disclosing-sensitive-data",
  disclosed="2023-03",
  outcomes=[{"kind": "settlement", "text": "More than $7 million in refunds and penalties", "year": 2024}]),

 co("OpenAI", "openai.com", ["ChatGPT"],
  title="ChatGPT bug showed other users’ chats and payment details", date="2023-03",
  affected="About 1.2% of ChatGPT Plus subscribers during a nine-hour window, including 440 people in Italy",
  categories=["Chat history titles", "Names", "Email addresses", "Billing addresses", "Partial payment card numbers (last four digits) and expiry dates"],
  description="On 20 March 2023 a software bug let some ChatGPT users see the titles of other users’ chats, and for some ChatGPT Plus subscribers, another person’s name, email, billing address and the last four digits of their card. OpenAI took ChatGPT offline and published an explanation. Italy’s data protection authority found OpenAI should have reported the breach to it, and in 2024 fined OpenAI €15 million, mostly over how it used personal data to train ChatGPT. OpenAI said it would appeal.",
  source_name="Garante per la protezione dei dati personali (Italy)",
  source_url="https://www.garanteprivacy.it/home/docweb/-/docweb-display/print/10085432",
  statement={"title": "March 20 ChatGPT outage: Here’s what happened", "url": "https://openai.com/index/march-20-chatgpt-outage/"},
  disclosed="2023-03",
  outcomes=[{"kind": "fine", "text": "€15 million fine from Italy’s data protection authority (appealed)", "year": 2024}]),

 co("Flagstar Bank", "flagstar.com", ["Flagstar", "Flagstar Bancorp", "Flagstar Financial", "New York Community Bank"],
  title="2021 ransomware attack on a US bank", date="2021-12",
  affected="About 1.5 million people",
  categories=["Names", "Social Security numbers", "Contact details"],
  description="In December 2021 ransomware attackers got into Flagstar Bank through a weakness in its Citrix systems, encrypted about 30% of its computers and stole personal data of about 1.5 million people. The US Securities and Exchange Commission found Flagstar later misled investors about the attack and fined it $3.55 million in 2024. Flagstar had already had data taken in the 2021 Accellion file-sharing breach.",
  source_name="US Securities and Exchange Commission",
  source_url="https://www.sec.gov/enforcement-litigation/administrative-proceedings/33-11343-s",
  disclosed="2022-06",
  outcomes=[{"kind": "fine", "text": "$3.55 million penalty from the SEC for misleading investors", "year": 2024}]),

 co("Bank of Ireland", "bankofireland.com", ["BOI", "Bank of Ireland Group"],
  title="Wrong customer data sent to the national credit register", date="2018-11", timing_unclear=True,
  affected="About 47,000 customers",
  categories=["Loan and credit history", "Names"],
  description="Between November 2018 and June 2019 Bank of Ireland reported 22 incidents in which incorrect customer data was sent to Ireland’s Central Credit Register, which lenders use to check people’s credit history. The data protection authority found 19 were personal data breaches that could have hurt customers’ credit records. It fined the bank €463,000 in 2022.",
  source_name=DPC, source_url="https://dataprotection.ie/en/dpc-guidance/decisions/inquiry-bank-ireland-group-plc",
  outcomes=[{"kind": "fine", "text": "€463,000 fine and a reprimand", "year": 2022}]),

 co("Irish Credit Bureau", "icb.ie", ["ICB", "Irish Credit Bureau DAC"],
  title="Software change wrongly updated credit records", date="2018-06",
  affected="About 15,000 credit records",
  categories=["Loan and credit history"],
  description="In 2018 a change to the Irish Credit Bureau’s software, which wasn’t tested properly, caused it to wrongly update the credit records of thousands of people, information that lenders rely on. The data protection authority fined it €90,000 in 2021.",
  source_name=DPC, source_url="https://dataprotection.ie/en/dpc-guidance/decisions/inquiry-irish-credit-bureau-dac",
  disclosed="2018-08",
  outcomes=[{"kind": "fine", "text": "€90,000 fine", "year": 2021}]),

 co("Dedalus Biologie", "dedalus.com", ["Dedalus", "Dedalus France"],
  title="Lab test data of nearly 500,000 patients leaked online", date="2021-02",
  affected="Nearly 500,000 people in France",
  categories=["Names", "Social security numbers", "Names of prescribing doctors", "Medical test results and health information"],
  description="In February 2021 a file with names, social security numbers and medical information of nearly 500,000 French patients was published online. It came from medical labs that used software from Dedalus Biologie. France’s data protection authority found the company had taken more data than needed during a software migration and had not encrypted it, and fined it €1.5 million in 2022.",
  source_name="European Data Protection Board (reporting the French CNIL decision)",
  source_url="https://edpb.europa.eu/news/national-news/2022/health-data-breach-dedalus-biologie-fined-15-million-euros_en",
  disclosed="2021-02",
  outcomes=[{"kind": "fine", "text": "€1.5 million fine from France’s data protection authority", "year": 2022}]),

 co("Fidelity National Financial", "fnf.com", ["FNF", "LoanCare", "Fidelity National Title", "Chicago Title"],
  title="2023 cyber attack on a title insurer", date="2023-11",
  affected="About 1.3 million people",
  categories=["Consumer personal data held for mortgages and property sales"],
  description="On 19 November 2023 Fidelity National Financial, the largest US title insurer, found an intruder who had installed malware and taken data from some of its systems. Home sales and mortgage payments were disrupted for days. It notified about 1.3 million people. In 2025 FNF and its mortgage servicing company LoanCare agreed to pay $5.9 million to settle a class action.",
  source_name="Fidelity National Financial filing (US Securities and Exchange Commission)",
  source_url="https://www.sec.gov/Archives/edgar/data/1331875/000133187525000013/fnf-20241231.htm",
  disclosed="2023-11",
  outcomes=[{"kind": "settlement", "text": "$5.9 million class action settlement (with LoanCare)", "year": 2025}]),

 co("Western Digital", "westerndigital.com", ["WD", "SanDisk", "My Cloud"],
  title="2023 theft of the online store database", date="2023-03",
  affected="Online store customers; no total given",
  categories=["Names", "Billing and shipping addresses", "Email addresses", "Phone numbers", "Passwords (hashed)", "Partial payment card numbers (encrypted)"],
  description="On 26 March 2023 Western Digital found that attackers had got into several of its systems, which also took its My Cloud storage service offline for days. The attackers copied the database of its online store, with names, addresses, contact details, hashed passwords and encrypted partial card numbers.",
  source_name="Western Digital", source_url="https://www.westerndigital.com/company/newsroom/press-releases/2023/2023-05-05-western-digital-provides-update-on-network-security-incident",
  statement={"title": "Western Digital Provides Update on Network Security Incident", "url": "https://www.westerndigital.com/company/newsroom/press-releases/2023/2023-05-05-western-digital-provides-update-on-network-security-incident"},
  disclosed="2023-04"),

 co("CircleCI", "circleci.com", [],
  title="2023 theft of customers’ stored secrets", date="2022-12",
  affected="CircleCI customers; it asked all of them to change their stored keys",
  categories=["Customers’ stored passwords, API keys and access tokens (encrypted, with keys that could be taken)", "Customer environment variables"],
  description="In December 2022 malware on an engineer’s laptop let an attacker steal a login session and take customer data from CircleCI, a service developers use to build and test code. This included secrets like API keys and access tokens; they were encrypted, but the attacker could also reach the keys. On 4 January 2023 CircleCI told all customers to change every secret stored with it.",
  source_name="CircleCI", source_url="https://circleci.com/blog/jan-4-2023-incident-report",
  statement={"title": "CircleCI incident report for January 4, 2023 security incident", "url": "https://circleci.com/blog/jan-4-2023-incident-report"},
  disclosed="2023-01"),

 co("Roku", "roku.com", [],
  title="2024 takeover of accounts with reused passwords", date="2024-03",
  affected="About 591,000 accounts in two attacks (15,363 and about 576,000)",
  categories=["Account logins (email addresses and passwords reused from other breaches)", "Names", "Partial payment card numbers"],
  description="In two attacks in early 2024, criminals logged in to about 591,000 Roku accounts using email addresses and passwords stolen from other sites. They made purchases in fewer than 400 accounts. Roku said its own systems were not breached, reset passwords, refunded charges and made two-step verification mandatory.",
  source_name="CBS News", source_url="https://www.cbsnews.com/news/roku-576000-accounts-compromised-recent-security-breach",
  disclosed="2024-03"),

 co("Evolve Bank & Trust", "getevolved.com", ["Evolve Bank", "Evolve"],
  title="2024 ransomware attack on a bank behind fintech apps", date="2024-02",
  affected="7,640,112 people",
  categories=["Names", "Social Security numbers", "Bank account numbers", "Contact details"],
  description="In February 2024 LockBit ransomware attackers got into Evolve Bank & Trust, a US bank that provides accounts for fintech apps such as Affirm, Mercury and Wise. After Evolve refused to pay, the attackers published the data. Evolve notified 7.6 million people, many of them customers of those apps.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2024/07/09/evolve-bank-says-ransomware-gang-stole-personal-data-on-millions-of-customers",
  disclosed="2024-06"),

 co("Patelco Credit Union", "patelco.org", ["Patelco"],
  title="2024 ransomware attack on a credit union", date="2024-05",
  affected="1,009,472 people",
  categories=["Names", "Social Security numbers", "Driver’s licence numbers", "Dates of birth", "Email addresses"],
  description="In May 2024 attackers got into the network of Patelco, a large California credit union. In late June ransomware shut down online banking and other services for about two weeks, and personal data of more than a million members and staff was stolen.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/patelco-credit-union-data-breach-impacts-over-1-million-people/",
  disclosed="2024-08"),

 co("Workday", "workday.com", [],
  title="2025 theft from a customer relationship platform", date="2025-08",
  affected="Workday gave no total",
  categories=["Business contact names", "Email addresses", "Phone numbers"],
  description="In August 2025 Workday, the HR software company, said attackers had tricked staff by phone and text into giving them access to a third-party customer relationship (CRM) platform it used. They took mostly business contact details. Workday said customers’ own Workday data was not touched.",
  source_name="The Register", source_url="https://www.theregister.com/2025/08/18/workday_crm_breach/",
  disclosed="2025-08"),

 co("Stellantis", "stellantis.com", ["Jeep", "Chrysler", "Dodge", "Ram", "Fiat", "Peugeot", "Alfa Romeo", "FCA"],
  title="2025 theft of North American customer contact data", date="2025-09", timing_unclear=True,
  affected="Stellantis gave no total",
  categories=["Customer contact details"],
  description="In September 2025 Stellantis, maker of Jeep, Chrysler, Dodge, Ram and Fiat, said attackers had got into a third-party platform used for its North American customer services and taken customer contact information. It said no financial information was taken.",
  source_name="Engadget", source_url="https://www.engadget.com/big-tech/stellantis-confirms-data-breach-involving-customers-contact-information-194136744.html",
  disclosed="2025-09"),

 co("Jaguar Land Rover", "jaguarlandrover.com", ["JLR", "Jaguar", "Land Rover", "Range Rover"],
  title="2025 cyber attack that stopped car production", date="2025-09",
  affected="JLR has not said whose data was affected",
  categories=["Some data (JLR has not said what)"],
  description="An attack at the start of September 2025 forced Jaguar Land Rover to shut down its computer systems, stopping production at its UK factories for weeks. On 10 September JLR said it now believed some data had been affected and that it had told regulators.",
  source_name="Jaguar Land Rover", source_url="https://media.jaguarlandrover.com/news/2025/09/statement-cyber-incident",
  statement={"title": "Statement on Cyber Incident", "url": "https://media.jaguarlandrover.com/news/2025/09/statement-cyber-incident"},
  disclosed="2025-09"),

 co("Harrods", "harrods.com", [],
  title="2025 theft of customer data from a supplier", date="2025-09", timing_unclear=True,
  affected="Online customers; Harrods gave no total (reports said about 430,000)",
  categories=["Names", "Contact details"],
  description="In September 2025 the London department store Harrods told customers that names and contact details had been taken after a system run by one of its suppliers was hacked. It said no passwords or payment details were involved and that it would not engage with the hackers.",
  source_name="TechRadar", source_url="https://www.techradar.com/pro/security/harrods-cyberattack-over-430-000-customers-have-data-stolen-heres-how-to-stay-safe",
  disclosed="2025-09"),

 co("Cartier", "cartier.com", [],
  title="2025 theft of client data", date="2025-06", timing_unclear=True,
  affected="Cartier gave no total",
  categories=["Names", "Email addresses", "Countries of residence"],
  description="In June 2025 the jeweller Cartier told clients that someone had briefly got into its systems and taken some client information, including names, email addresses and countries. It said passwords and payment details were not taken.",
  source_name="The Register", source_url="https://www.theregister.com/2025/06/03/cartier_attack_data_theft/",
  disclosed="2025-06"),

 co("Iberdrola", "iberdrola.es", ["Curenergía", "Iberdrola España"],
  title="2024 theft of energy customers’ data through a supplier", date="2024-05",
  affected="About 850,000 customers in Spain",
  categories=["Names", "National ID numbers", "Home addresses", "Phone numbers", "Email addresses"],
  description="In May 2024 attackers got into Iberdrola customer databases through a supplier and took personal data of about 850,000 customers in Spain, including customers of its subsidiary Curenergía. Iberdrola said no bank details were accessed.",
  source_name="Infosecurity Magazine", source_url="https://infosecurity-magazine.com/news/scottish-power-parent-data-breach",
  disclosed="2024-05"),

 co("Myspace", "myspace.com", ["MySpace"],
  title="Hundreds of millions of old accounts leaked", date="2013", timing_unclear=True,
  affected="About 360 million accounts",
  categories=["Usernames", "Email addresses", "Passwords (weakly hashed)"],
  description="In May 2016 login details from hundreds of millions of Myspace accounts, created before June 2013 on its old platform, were offered for sale online. Myspace’s owner confirmed the breach, reset passwords and said the passwords had been stored with weak protection that could be cracked.",
  source_name="ITPro", source_url="https://www.itpro.com/hacking/26642/427m-myspace-passwords-allegedly-leaked-online",
  disclosed="2016-05"),

 co("Zynga", "zynga.com", ["Words With Friends", "Draw Something"],
  title="2019 theft of game player accounts", date="2019-09",
  affected="About 173 million accounts",
  categories=["Usernames", "Email addresses", "Passwords (hashed)", "Phone numbers (some players)"],
  description="In September 2019 a hacker got into a database of Zynga, the maker of Words With Friends and Draw Something, and took login details of millions of players. Zynga confirmed player account information may have been accessed and reset affected passwords. The data of about 173 million accounts later circulated online.",
  source_name="TechRadar", source_url="https://techradar.com/news/love-playing-draw-something-or-words-with-friends-change-your-password-now",
  disclosed="2019-09"),

 co("Sony Pictures Entertainment", "sonypictures.com", ["Sony Pictures", "SPE"],
  title="2014 hack of a film studio", date="2014-11",
  affected="Current and former employees and their families (a settlement covered about 437,000 people)",
  categories=["Names", "Social Security numbers", "Salary details", "Medical information", "Internal emails", "Unreleased films"],
  description="In November 2014 attackers broke into Sony Pictures, wiped computers and published internal emails, unreleased films and personal data of employees, including Social Security numbers, salaries and medical information. The US government blamed North Korea. In 2015 Sony agreed to pay up to $8 million to settle a class action by former employees.",
  source_name="CBS News", source_url="https://www.cbsnews.com/sanfrancisco/news/judge-oks-sony-settlement-in-class-action-lawsuit-over-massive-2014-data-breach/",
  disclosed="2014-12",
  outcomes=[{"kind": "settlement", "text": "Up to $8 million class action settlement with employees", "year": 2015}]),

 co("Monzo", "monzo.com", ["Monzo Bank"],
  title="Card PINs stored in internal log files", date="2019-02", timing_unclear=True,
  affected="Some customers; Monzo gave no total",
  categories=["Card PINs (encrypted, readable by some staff)"],
  description="In August 2019 the UK bank Monzo found that for about six months some customers’ card PINs had been recorded in encrypted log files that its engineers could read. Monzo said no one outside the company had access, deleted the data and asked affected customers to change their PIN.",
  source_name="Monzo", source_url="https://monzo.com/blog/2019/08/05/weve-fixed-an-issue-storing-some-customers-pins",
  statement={"title": "We’ve fixed an issue that meant we weren’t storing some customers’ PINs correctly", "url": "https://monzo.com/blog/2019/08/05/weve-fixed-an-issue-storing-some-customers-pins"},
  disclosed="2019-08"),

 co("Klarna", "klarna.com", [],
  title="2021 app error showed people other users’ details", date="2021-05",
  affected="About 68,000 users had their details shown to others; about 11,000 saw identifiable details",
  categories=["Names", "Home addresses", "Email addresses", "Dates of birth", "Phone numbers"],
  description="On 27 May 2021 a faulty update to the Klarna app made it show some users other people’s account information for about 31 minutes. Klarna said no card or bank details were shown and nobody could take over another account, and published a detailed report.",
  source_name="Klarna", source_url="https://www.klarna.com/international/blog/detailed-incident-report-incorrect-cache-configuration-leading-to-klarna-app-exposing-personal-information/",
  statement={"title": "Detailed incident report: Incorrect Cache Configuration leading to Klarna App Exposing Personal Information", "url": "https://www.klarna.com/international/blog/detailed-incident-report-incorrect-cache-configuration-leading-to-klarna-app-exposing-personal-information/"},
  disclosed="2021-05"),

 co("Panera Bread", "panerabread.com", ["Panera"],
  title="Website left customer records readable to anyone", date="2017-08", timing_unclear=True,
  affected="Panera said about 10,000; researchers estimated millions",
  categories=["Names", "Email addresses", "Home addresses", "Dates of birth", "Last four digits of payment cards"],
  description="A security researcher told Panera Bread in August 2017 that its website let anyone read customers’ account records in plain text. It was only fixed after the security journalist Brian Krebs reported it in April 2018. Panera said about 10,000 records were exposed; researchers estimated far more.",
  source_name="Engadget", source_url="https://www.engadget.com/2018/04/02/panera-bread-left-millions-of-customer-records-exposed/",
  disclosed="2018-04"),

 co("Chick-fil-A", "chick-fil-a.com", ["Chick-fil-A One"],
  title="2023 takeover of app accounts with reused passwords", date="2022-12",
  affected="71,473 people",
  categories=["Names", "Email addresses", "Partial payment card numbers", "Rewards account balances"],
  description="From December 2022 to February 2023 criminals used email addresses and passwords stolen elsewhere to log in to Chick-fil-A app accounts. Chick-fil-A reset passwords, removed stored cards and restored stolen rewards credit.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/over-71k-impacted-by-credential-stuffing-attacks-on-chick-fil-a-accounts/",
  disclosed="2023-03"),

 co("Tesla", "tesla.com", ["Tesla Motors"],
  title="2023 leak of employee data by former staff", date="2023-05",
  affected="75,735 people, mostly current and former employees",
  categories=["Names", "Home addresses", "Phone numbers", "Employment records", "Social Security numbers"],
  description="Tesla said two former employees leaked internal data, including personal data of 75,735 people, to the German newspaper Handelsblatt, which reported on it in May 2023 and did not publish the personal details. Tesla sued the two and got their devices seized.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2023/08/21/tesla-breach-employee-insider/",
  disclosed="2023-08"),

 co("Ferrari", "ferrari.com", [],
  title="2023 ransom demand over client contact details", date="2023-03",
  affected="Ferrari gave no total",
  categories=["Client names", "Home addresses", "Email addresses", "Phone numbers"],
  description="In March 2023 Ferrari said it had received a ransom demand from someone who had some of its client contact details. It refused to pay, said no payment or bank details or details of cars owned were taken, and told clients.",
  source_name="Ferrari", source_url="https://www.ferrari.com/en-EN/corporate/articles/cyber-incident-in-ferrari",
  statement={"title": "Cyber incident in Ferrari", "url": "https://www.ferrari.com/en-EN/corporate/articles/cyber-incident-in-ferrari"},
  disclosed="2023-03"),
]

have = {c["name"].lower() for c in d["companies"]}
for c in new:
    assert c["name"].lower() not in have, "already in the database: " + c["name"]
d["companies"] += new
d["updated"] = "2026-12-06"
DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("added %d companies, now %d" % (len(new), len(d["companies"])))
