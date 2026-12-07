"""Batch 19 (December 2026): US health care, insurance and lending. Records cite a regulator, court or the company where possible,
otherwise an established news outlet reporting the company's own confirmation.

Run from the repository root:  python3 tools/batches/2026-12-batch-19.py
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

HHS = "US Department of Health and Human Services"

new = [
 co("UCLA Health", "uclahealth.org", ["UCLA Health System"],
  title="2014 hack of a hospital network", date="2014-09",
  affected="About 4.5 million people",
  categories=["Names", "Home addresses", "Dates of birth", "Social Security numbers", "Medical record numbers", "Medicare and health plan ID numbers", "Medical conditions and procedures"],
  description="In July 2015 UCLA Health said hackers had been inside parts of its network that held patient data since as early as September 2014. It notified about 4.5 million people, and said the data was not encrypted.",
  source_name="Los Angeles Times", source_url="https://www.latimes.com/business/la-fi-ucla-medical-data-20150717-story.html",
  disclosed="2015-07",
  outcomes=[{"kind": "settlement", "text": "UCLA Health agreed to a $7.5 million class action settlement, including money for better security.", "year": 2019}]),

 co("Advocate Health Care", "advocatehealth.com", ["Advocate Aurora Health", "Advocate Medical Group"],
  title="2013 theft of unencrypted computers", date="2013-07",
  affected="About 4 million patients",
  categories=["Names", "Home addresses", "Dates of birth", "Social Security numbers", "Health insurance information", "Medical diagnoses and treatment information"],
  description="In July 2013 four unencrypted desktop computers with patient data were stolen from an Advocate Medical Group office in Illinois, the largest of three incidents that year. The US health department found Advocate had not properly assessed risks or protected the data.",
  source_name=HHS, source_url="https://www.hhs.gov/hipaa/for-professionals/compliance-enforcement/agreements/advocate/index.html",
  disclosed="2013-08",
  outcomes=[{"kind": "settlement", "text": "Advocate paid $5.55 million to the US health department, then the largest such settlement.", "year": 2016}]),

 co("NewYork-Presbyterian Hospital", "nyp.org", ["NewYork-Presbyterian", "Columbia University Medical Center"],
  title="2010 patient records found through internet search", date="2010-09",
  affected="6,800 patients",
  categories=["Patient health status", "Vital signs", "Medications", "Laboratory test results"],
  description="In September 2010 patient records from NewYork-Presbyterian Hospital and Columbia University turned up in internet search results after a Columbia doctor tried to take a personal server off their shared network. The US health department found neither had protected the data properly.",
  source_name=HHS, source_url="https://www.hhs.gov/hipaa/for-professionals/compliance-enforcement/agreements/ny-and-presbyterian-hospital/index.html",
  disclosed="2010-09",
  outcomes=[{"kind": "settlement", "text": "The hospital and Columbia paid $4.8 million in total to the US health department.", "year": 2014}]),

 co("MD Anderson Cancer Center", "mdanderson.org", ["MD Anderson", "University of Texas MD Anderson Cancer Center"],
  title="2012 and 2013 loss of unencrypted laptop and USB drives", date="2012-04",
  affected="About 35,000 patients",
  categories=["Names", "Social Security numbers", "Medical diagnoses and treatment information", "Clinical research data"],
  description="In 2012 a laptop was stolen from a doctor’s home and two USB drives were lost, all unencrypted and holding data on about 35,000 MD Anderson patients. The US health department fined the cancer centre, but a federal appeals court later overturned the fine.",
  source_name="US Court of Appeals for the Fifth Circuit", source_url="https://www.ca5.uscourts.gov/opinions/pub/19/19-60226-CV0.pdf",
  disclosed="2012-06",
  outcomes=[{"kind": "fine", "text": "The US health department ordered MD Anderson to pay $4.3 million.", "year": 2018},
            {"kind": "court", "text": "A federal appeals court threw out the fine as arbitrary.", "year": 2021}]),

 co("CareFirst BlueCross BlueShield", "carefirst.com", ["CareFirst"],
  title="2014 hack of a health insurer", date="2014-06",
  affected="About 1.1 million members",
  categories=["Names", "Dates of birth", "Email addresses", "Member ID numbers", "Usernames"],
  description="In May 2015 CareFirst, a health insurer in Maryland, Washington DC and Virginia, said attackers had got into a database in June 2014 holding data of people who used its websites. It said Social Security numbers, medical and financial details were not in that database.",
  source_name="US Court of Appeals for the DC Circuit", source_url="https://law.justia.com/cases/federal/appellate-courts/cadc/16-7108/16-7108-2017-08-01.html",
  disclosed="2015-05",
  outcomes=[{"kind": "court", "text": "A federal appeals court let members’ lawsuit go ahead, ruling that the risk of identity theft was enough to sue.", "year": 2017}]),

 co("BlueCross BlueShield of Tennessee", "bcbst.com", ["BCBS of Tennessee", "BCBST"],
  title="2009 theft of 57 hard drives", date="2009-10",
  affected="More than 1 million members",
  categories=["Names", "Social Security numbers", "Dates of birth", "Health plan ID numbers", "Medical diagnosis codes"],
  description="In October 2009 thieves took 57 unencrypted hard drives with recordings and screenshots of customer service calls from a closet in a former BlueCross BlueShield of Tennessee office. The US health department found the insurer had not done enough to protect the data.",
  source_name=HHS, source_url="https://www.hhs.gov/hipaa/for-professionals/compliance-enforcement/examples/bcbst-agreement/index.html",
  disclosed="2009-11",
  outcomes=[{"kind": "settlement", "text": "The insurer paid $1.5 million, the US health department’s first settlement under its new 2009 breach rules.", "year": 2012}]),

 co("Horizon Blue Cross Blue Shield of New Jersey", "horizonblue.com", ["Horizon BCBSNJ", "Horizon Blue Cross"],
  title="2013 theft of two unencrypted laptops", date="2013-11",
  affected="About 690,000 members",
  categories=["Names", "Home addresses", "Dates of birth", "Social Security numbers", "Insurance ID numbers", "Some clinical information"],
  description="In November 2013 two laptops were stolen from Horizon Blue Cross Blue Shield of New Jersey’s headquarters. They were cabled to desks but not encrypted, and held data on about 690,000 members.",
  source_name="New Jersey Attorney General", source_url="https://nj.gov/oag/newsreleases17/pr20170217a.html",
  disclosed="2014-01",
  outcomes=[{"kind": "settlement", "text": "Horizon paid $1.1 million to New Jersey and agreed to improve its security.", "year": 2017}]),

 co("Fresenius Medical Care", "fmcna.com", ["Fresenius Medical Care North America", "Fresenius Kidney Care"],
  title="2012 thefts and losses of devices with patient data", date="2012-02",
  affected="Patients at five dialysis sites; no total given",
  categories=["Names", "Social Security numbers", "Health insurance information", "Medical information"],
  description="In 2012 five separate incidents at Fresenius Medical Care facilities, including stolen computers and an unencrypted USB drive, exposed patient data. The US health department found the dialysis company had not properly assessed risks across its sites.",
  source_name=HHS, source_url="https://www.hhs.gov/hipaa/for-professionals/compliance-enforcement/agreements/fresenius-medical-care/index.html",
  disclosed="2012-07",
  outcomes=[{"kind": "settlement", "text": "Fresenius paid $3.5 million to the US health department.", "year": 2018}]),

 co("Touchstone Medical Imaging", "touchstoneimaging.com", ["Touchstone Imaging"],
  title="2014 patient data left open on a file server", date="2014-05",
  affected="307,839 people",
  categories=["Names", "Dates of birth", "Home addresses", "Social Security numbers", "Medical imaging details"],
  description="In 2014 the FBI told Touchstone Medical Imaging, a diagnostic imaging company in Tennessee, that its file server allowed anonymous access, which exposed patient data to the internet. The US health department found Touchstone had been slow to investigate and notify patients.",
  source_name=HHS, source_url="https://www.hhs.gov/hipaa/for-professionals/compliance-enforcement/agreements/tmi/index.html",
  disclosed="2014-10",
  outcomes=[{"kind": "settlement", "text": "Touchstone paid $3 million to the US health department.", "year": 2019}]),

 co("Cottage Health", "cottagehealth.org", ["Santa Barbara Cottage Hospital"],
  title="2013 and 2015 patient records left open online", date="2013-12",
  affected="About 62,500 people",
  categories=["Names", "Home addresses", "Dates of birth", "Social Security numbers", "Diagnoses and medical procedures", "Lab test results"],
  description="In December 2013 and again in December 2015 patient records held by Cottage Health, a hospital group in California, were left reachable from the internet because of server settings. The US health department found it had not properly assessed risks or fixed weaknesses.",
  source_name=HHS, source_url="https://www.hhs.gov/hipaa/for-professionals/compliance-enforcement/agreements/cottage-health/index.html",
  disclosed="2014-01",
  outcomes=[{"kind": "settlement", "text": "Cottage Health paid $2 million to California.", "year": 2019},
            {"kind": "settlement", "text": "Cottage Health paid $3 million to the US health department.", "year": 2019}]),

 co("Athens Orthopedic Clinic", "athensorthopedicclinic.com", [],
  title="2016 theft and ransom of patient records", date="2016-06",
  affected="208,557 patients",
  categories=["Names", "Social Security numbers", "Dates of birth", "Home addresses", "Medical procedures and tests", "Health insurance information"],
  description="In June 2016 the hacking group The Dark Overlord used a supplier’s stolen login to get into Athens Orthopedic Clinic in Georgia, stole patient records and demanded a ransom, posting some of them for sale. The US health department found the clinic had long-standing security failings.",
  source_name=HHS, source_url="https://www.hhs.gov/hipaa/for-professionals/compliance-enforcement/agreements/aoc/index.html",
  disclosed="2016-07",
  outcomes=[{"kind": "settlement", "text": "The clinic paid $1.5 million to the US health department.", "year": 2020}]),

 co("Lifespan", "lifespan.org", ["Brown University Health", "Rhode Island Hospital"],
  title="2017 theft of an unencrypted laptop", date="2017-02",
  affected="20,431 patients",
  categories=["Names", "Medical record numbers", "Demographic information", "Medication and health information"],
  description="In February 2017 an employee’s unencrypted laptop with patient data was stolen from their car. The US health department found that Lifespan, Rhode Island’s largest health system, knew for years it lacked encryption on devices and did not fix it.",
  source_name=HHS, source_url="https://www.hhs.gov/hipaa/for-professionals/compliance-enforcement/agreements/lifespan/index.html",
  disclosed="2017-04",
  outcomes=[{"kind": "settlement", "text": "Lifespan paid $1.04 million to the US health department.", "year": 2020}]),

 co("UW Medicine", "uwmedicine.org", ["University of Washington Medicine"],
  title="2018 patient data left on a public website", date="2018-12",
  affected="About 974,000 patients",
  categories=["Names", "Medical record numbers", "Names of medical studies and lab tests"],
  description="In February 2019 UW Medicine said an internal error had put files with patient data on a public website in December 2018, where search engines could find them. It said no medical records, financial details or Social Security numbers were in the files.",
  source_name="UW Medicine", source_url="https://newsroom.uw.edu/news/data-error-exposes-patient-information",
  disclosed="2019-02"),

 co("UnityPoint Health", "unitypoint.org", [],
  title="2018 phishing attack on staff email", date="2018-03",
  affected="About 1.4 million patients",
  categories=["Names", "Home addresses", "Dates of birth", "Medical record numbers", "Medical diagnoses and treatment information", "Some Social Security numbers"],
  description="In 2018 attackers sent UnityPoint Health staff emails that looked like they came from an executive and got into some email accounts holding patient data, the second such attack that year. The Iowa health system notified about 1.4 million patients.",
  source_name="Becker’s Hospital Review", source_url="https://www.beckershospitalreview.com/cybersecurity/unitypoint-health-data-breach-affects-1-4m-patients.html",
  disclosed="2018-07",
  outcomes=[{"kind": "settlement", "text": "UnityPoint agreed to a $2.8 million class action settlement.", "year": 2022}]),

 co("Lurie Children’s Hospital", "luriechildrens.org", ["Ann & Robert H. Lurie Children's Hospital of Chicago", "Lurie Children's"],
  title="2024 Rhysida ransomware attack", date="2024-01",
  affected="791,784 people",
  categories=["Names", "Home addresses", "Dates of birth", "Social Security numbers", "Health insurance information", "Medical conditions and diagnoses"],
  description="In late January 2024 the Rhysida ransomware gang got into the systems of Lurie Children’s Hospital in Chicago, which took its systems offline for weeks. The hospital refused to pay, and later notified about 790,000 patients and others that their data had been taken.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/chicago-childrens-hospital-says-791000-impacted-by-ransomware-attack/",
  disclosed="2024-06"),

 co("McLaren Health Care", "mclaren.org", ["McLaren"],
  title="2023 ALPHV ransomware attack", date="2023-07",
  affected="About 2.2 million people",
  categories=["Names", "Social Security numbers", "Health insurance information", "Dates of birth", "Medical information"],
  description="Ransomware attackers were inside McLaren Health Care’s network in Michigan from late July to late August 2023. McLaren later notified about 2.2 million people. In August 2024 it was hit by ransomware again.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2023/11/13/mclaren-cyberattack-millions-patients-ransomware/",
  disclosed="2023-11"),

 co("Perry Johnson & Associates", "pjats.com", ["PJ&A", "Perry Johnson"],
  title="2023 hack of a medical transcription company", date="2023-03",
  affected="About 9 million patients",
  categories=["Names", "Dates of birth", "Home addresses", "Medical record numbers", "Medical transcripts", "Some Social Security numbers"],
  description="Between March and May 2023 hackers got into Perry Johnson & Associates, which types up doctors’ dictated notes for hospitals such as Northwell Health in New York, and took files with patient details and medical transcripts on about 9 million people.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2023/11/15/9-million-patients-had-data-stolen-after-us-medical-transcription-firm-hacked/",
  disclosed="2023-11"),

 co("MCNA Dental", "mcna.net", ["Managed Care of North America"],
  title="2023 LockBit ransomware attack", date="2023-02",
  affected="About 8.9 million people",
  categories=["Names", "Home addresses", "Dates of birth", "Social Security numbers", "Health insurance information", "Dental care and medical records"],
  description="Between late February and early March 2023 the LockBit gang got into the systems of MCNA Dental, one of the biggest US dental insurers for children and families on Medicaid, and took data on about 8.9 million people. MCNA refused to pay and the gang published it.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2023/05/31/ransomware-attack-on-us-dental-insurance-giant-exposes-data-of-9-million-patients/",
  disclosed="2023-05"),

 co("Regal Medical Group", "regalmed.com", ["Lakeside Medical Group", "Heritage Provider Network"],
  title="2022 ransomware attack on doctor groups", date="2022-12",
  affected="About 3.3 million patients",
  categories=["Names", "Home addresses", "Dates of birth", "Social Security numbers", "Diagnoses and lab test results", "Prescription and medication health information"],
  description="In December 2022 ransomware hit Regal Medical Group and three related doctor networks in Southern California. They later notified about 3.3 million patients that their personal and medical data may have been taken.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/3-3-million-impacted-by-ransomware-attack-at-california-healthcare-provider/",
  disclosed="2023-02"),

 co("Shields Health Care Group", "shields.com", ["Shields"],
  title="2022 hack of a medical imaging provider", date="2022-03",
  affected="About 2 million people",
  categories=["Names", "Social Security numbers", "Dates of birth", "Home addresses", "Health insurance information", "Diagnoses and medical records"],
  description="In March 2022 hackers got into Shields Health Care Group, which runs MRI and other imaging centres for hospitals in Massachusetts, and took data on about 2 million patients.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/data-breach-shields-health-care-group-impacts-2-million-patients/",
  disclosed="2022-06",
  outcomes=[{"kind": "settlement", "text": "Shields agreed to a $15.35 million class action settlement.", "year": 2024}]),

 co("Cencora", "cencora.com", ["AmerisourceBergen"],
  title="2024 theft of patient support program data", date="2024-02",
  affected="About 1.4 million people, across patient programs of dozens of drug makers",
  categories=["Names", "Home addresses", "Dates of birth", "Health diagnoses", "Prescription and medication health information"],
  description="In February 2024 Cencora, one of the largest US drug distributors, found that data had been taken from its systems. It held patient data for support programs it runs for drug makers such as Novartis and Bayer, which later notified affected patients.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2024/05/24/cencora-americans-health-data-stolen-breach-cyberattack/",
  disclosed="2024-02",
  outcomes=[{"kind": "settlement", "text": "Cencora agreed to a $40 million class action settlement.", "year": 2025}]),

 co("Prospect Medical Holdings", "pmh.com", ["Prospect Medical"],
  title="2023 Rhysida ransomware attack on hospitals", date="2023-07",
  affected="More than 340,000 people",
  categories=["Names", "Social Security numbers", "Home addresses", "Dates of birth", "Medical records and health insurance information"],
  description="On 1 August 2023 ransomware took down systems at Prospect Medical Holdings’ hospitals and clinics in Connecticut, Pennsylvania, Rhode Island and California, forcing some emergency rooms to turn away ambulances for weeks. The Rhysida gang claimed it took patient and employee data.",
  source_name="Connecticut Attorney General", source_url="https://portal.ct.gov/ag/press-releases/2023-press-releases/attorney-general-tong-statement-on-prospect-medical-cyberattack",
  disclosed="2023-08"),

 co("Tenet Healthcare", "tenethealth.com", ["Tenet"],
  title="2022 cyberattack on hospitals", date="2022-04",
  affected="About 1.2 million patients of two San Antonio affiliates",
  categories=["Names", "Home addresses", "Medical records", "Health insurance information"],
  description="In April 2022 a cyberattack disrupted IT systems at Tenet Healthcare hospitals, forcing some to use paper records and turn away ambulances. Tenet, one of the largest US hospital companies, later said data on about 1.2 million patients of its San Antonio affiliates, Baptist Medical Center and Resolute Health, had been taken.",
  source_name="SC Media", source_url="https://www.scworld.com/editorial/analysis/breach/tenet-health-sued-after-affiliate-hack-health-data-theft-impacting-1-2m",
  disclosed="2022-04"),

 co("CNA Financial", "cna.com", ["CNA Insurance"],
  title="2021 ransomware attack on an insurer", date="2021-03",
  affected="About 75,000 people",
  categories=["Names", "Social Security numbers", "Health benefit information"],
  description="In March 2021 ransomware encrypted thousands of computers at CNA, one of the largest US commercial insurers. CNA later notified about 75,000 people, mostly current and former employees and their families, and was widely reported to have paid a $40 million ransom.",
  source_name="Bloomberg", source_url="https://www.bloomberg.com/news/articles/2021-05-20/cna-financial-paid-40-million-in-ransom-after-march-cyberattack",
  disclosed="2021-03"),

 co("HealthEquity", "healthequity.com", [],
  title="2024 theft through a partner’s account", date="2024-03",
  affected="About 4.3 million people",
  categories=["Names", "Home addresses", "Phone numbers", "Social Security numbers", "Employer information", "Health savings account and payment card information"],
  description="In 2024 HealthEquity, which runs health savings accounts for US employers, said an attacker had used a partner’s stolen login to get into data stored outside its main systems. It notified about 4.3 million people.",
  source_name="TechCrunch", source_url="https://techcrunch.com/2024/07/30/healthequity-data-breach-affects-4-3-million-people/",
  disclosed="2024-07"),

 co("Nelnet Servicing", "nelnet.com", ["Nelnet", "EdFinancial", "Oklahoma Student Loan Authority"],
  title="2022 student loan account data exposed", date="2022-06",
  affected="About 2.5 million student loan borrowers",
  categories=["Names", "Home addresses", "Email addresses", "Phone numbers", "Social Security numbers"],
  description="In June and July 2022 a flaw let someone get into the systems of Nelnet Servicing, which ran the loan portals for EdFinancial and the Oklahoma Student Loan Authority, and take data on about 2.5 million borrowers.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/25-million-impacted-data-breach-nelnet-servicing/",
  disclosed="2022-08"),

 co("OneMain Financial", "onemainfinancial.com", ["OneMain"],
  title="Security failings at a lender, including a 2018 breach", date="2018-03", timing_unclear=True,
  affected="OneMain gave no total",
  categories=["Names", "Social Security numbers", "Loan account details", "Customer login access"],
  description="New York’s financial regulator found that OneMain, a personal loan company, had serious cybersecurity failings, including shared administrator passwords, a password list stored in a plain file named “PASSWORDS”, and weak control of suppliers, and that it had suffered breaches including a 2018 incident at a supplier.",
  source_name="New York State Department of Financial Services", source_url="https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202305241",
  disclosed="2023-05",
  outcomes=[{"kind": "fine", "text": "OneMain paid a $4.25 million penalty to New York’s financial regulator.", "year": 2023}]),

 co("Children’s Hospital Colorado", "childrenscolorado.org", ["Children's Hospital Colorado"],
  title="2017 and 2020 phishing attacks on staff email", date="2017-04",
  affected="About 15,000 patients",
  categories=["Names", "Dates of birth", "Medical record numbers", "Health and treatment information", "Some Social Security numbers"],
  description="Phishing attacks in 2017 and 2020 gave outsiders access to Children’s Hospital Colorado staff email accounts holding patient information. The US health department found the hospital had turned off two-step login on one account and had not properly assessed risks.",
  source_name=HHS, source_url="https://www.hhs.gov/about/news/2024/07/23/hhs-office-civil-rights-settles-hipaa-privacy-security-rule-violations-childrens-hospital-colorado.html",
  disclosed="2020-08",
  outcomes=[{"kind": "fine", "text": "The hospital paid $548,265 to the US health department.", "year": 2024}]),

 co("Ardent Health Services", "ardenthealth.com", ["Ardent Health"],
  title="2023 ransomware attack on hospitals", date="2023-11",
  affected="Ardent gave no total",
  categories=["Names", "Social Security numbers", "Dates of birth", "Medical information", "Health insurance information"],
  description="On Thanksgiving 2023 ransomware forced Ardent Health Services, which runs about 30 hospitals in six US states, to take its systems offline and divert ambulances from some emergency rooms for days. It later notified patients that data had been taken.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/ardent-hospitals-diverting-patients-following-ransomware-attack/",
  disclosed="2023-11"),

 co("Hospital Sisters Health System", "hshs.org", ["HSHS"],
  title="2023 cyberattack on a hospital group", date="2023-08",
  affected="About 882,000 people",
  categories=["Names", "Social Security numbers", "Dates of birth", "Medical record numbers", "Health insurance information"],
  description="In late August 2023 a cyberattack shut down systems at Hospital Sisters Health System, which runs 13 hospitals in Illinois and Wisconsin, for weeks, including its phones and patient portal. It later notified about 882,000 people that data had been taken.",
  source_name="SecurityWeek", source_url="https://www.securityweek.com/information-of-883000-stolen-in-crippling-attack-on-hospital-sisters-health-system/",
  disclosed="2023-08"),
]
have = {c["name"].lower() for c in d["companies"]}
for c in new:
    assert c["name"].lower() not in have, "already in the database: " + c["name"]
d["companies"] += new
d["updated"] = "2026-12-07"
DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("added %d companies, now %d" % (len(new), len(d["companies"])))
