"""Authored synthetic source material; build only the draft v1 benchmark assets."""

import hashlib
import json
from pathlib import Path

VERSION = "multilingual-realistic-v1"
ROOT = Path(__file__).parent / "datasets"

# Four passages per document: scope, exception/conditions, table, procedure.
# All entities and policies below are fictional, not advice or real notices.
DOCUMENTS = [
    (
        "academic",
        "Veyara Institute: Academic Regulation AR-27",
        [
            (
                "AR-27 applies to the 2027 four-year B.Tech intake at Ve"
                "yara Institute. Graduation requires 160 earned credits "
                "and a cumulative grade point average of at least 5.00. "
                "Audit courses carry no earned credits."
            ),
            (
                "A student may replace one failed open elective with ano"
                "ther approved open elective before semester six. Core c"
                "ourses cannot be replaced. A replacement still requires"
                " the programme chair's written approval; it does not er"
                "ase the failed attempt from the transcript."
            ),
            (
                "Credit classification | Required credits\nCore courses |"
                " 100\nProgramme electives | 32\nOpen electives | 16\nProje"
                "ct | 12\nAudit courses | 0"
            ),
            (
                "Submit an elective replacement request through the acad"
                "emic desk by 12 January 2027, 16:00 IST. The chair will"
                " publish decisions by 19 January 2027. Late requests mo"
                "ve to the next semester; the January decision date is n"
                "ot a second application deadline."
            ),
        ],
        [
            "Under AR-27, what minimum credits and CGPA do I need to graduate?",
            ("ఒక తప్పిన ఓపెన్ ఎలెక్టివ్ బదులు ఇంకో కోర్సు తీసుకుంటే పాత ఫెయిల్ రికార్డు పోతుందా?"),
            "वैकल्पिक विषय बदलने की अर्जी कब तक देनी है, और निर्णय कब आएगा?",
            (
                "AR-27లో audit credits graduationకి count అవుతాయా, faile"
                "d core courseని electiveతో replace చేయవచ్చా?"
            ),
            "How many credits must come from programme electives rather than open electives?",
            "హాస్టల్ గదిలో ఎంతమంది విద్యార్థులు ఉండాలి?",
        ],
    ),
    (
        "examinations",
        "Nirava College: Examination Circular EX-14",
        [
            (
                "EX-14 covers semester-end examinations at Nirava Colleg"
                "e. Students normally need 75% attendance in each course"
                " and a valid examination registration. Attendance is as"
                "sessed course by course, not as a semester-wide average"
                "."
            ),
            (
                "Students with attendance from 65% to below 75% may requ"
                "est condonation for a documented medical absence. The e"
                "xamination board must approve the request. Attendance b"
                "elow 65% cannot be condoned, and payment of a fee alone"
                " does not guarantee permission."
            ),
            (
                "Examination service | Fee in INR\nRegular course registr"
                "ation | 600\nSupplementary course registration | 850\nMed"
                "ical condonation request | 300\nAnswer-script copy | 150"
            ),
            (
                "Regular examination registration closes on 8 March 2027"
                " at 17:00 IST. Medical condonation requests close on 5 "
                "March 2027. Supplementary registration uses a separate "
                "window ending 15 March 2027."
            ),
        ],
        [
            "EX-14 के अनुसार सामान्य परीक्षा पात्रता के लिए कितनी उपस्थिति चाहिए?",
            ("నా attendance 68% అయితే medical proof ఇచ్చి exam permission పొందవచ్చా, fee pay చేస్తే సరిపోతుందా?"),
            (
                "What are the separate deadlines for medical condonation"
                " and regular exam registration?"
            ),
            ("నా ఒక కోర్సులో 64% హాజరు ఉంది. సెమిస్టర్ సగటు 80% ఉన్నా ఆ కోర్సుకు పరీక్ష రాయవచ్చా?"),
            "नियमित और पूरक परीक्षा के प्रति विषय शुल्क में कितना अंतर है?",
            "Exam hallకి college shuttle ఏ timeకి వస్తుంది?",
        ],
    ),
    (
        "scholarship",
        "Sahira Learning Trust: Scholarship SCH-09",
        [
            (
                "SCH-09 is a fictional tuition scholarship for first-yea"
                "r undergraduates at Veyara Institute. Applicants need a"
                "t least 80% in their qualifying examination and annual "
                "household income not exceeding INR 240000. The award do"
                "es not cover hostel charges."
            ),
            (
                "An applicant already receiving another full tuition sch"
                "olarship is ineligible. A partial book grant is allowed"
                ". Students with a certified disability may apply with 7"
                "5% marks; the income ceiling remains unchanged. Renewal"
                " requires a CGPA of 6.50 and no disciplinary suspension"
                "."
            ),
            (
                "Award component | Annual maximum in INR\nTuition support"
                " | 30000\nBook allowance | 4000\nHostel support | Not pro"
                "vided"
            ),
            (
                "Upload the marks sheet, income certificate and admissio"
                "n letter by 30 June 2027, 18:00 IST. Corrections to sub"
                "mitted applications are allowed until 3 July 2027; new "
                "applications are not accepted during the correction win"
                "dow."
            ),
        ],
        [
            "What marks and household income limits apply to SCH-09?",
            ("పుస్తకాల కోసం చిన్న గ్రాంట్ తీసుకుంటున్నాను. అందువల్ల ఈ స్కాలర్\u200cషిప్\u200cకు అనర్హుడిని అవుతానా?"),
            ("क्या 2 जुलाई को पहली बार छात्रवृत्ति आवेदन कर सकता हूँ, या वह केवल सुधार का समय है?"),
            "Certified disabilityతో 77% marks, income 230000 ఉంటే SCH-09కి eligibleనా?",
            "What is the combined annual ceiling for tuition support and the book allowance?",
            "ఎంపికైన విద్యార్థులకు ల్యాప్‌టాప్ ఏ కంపెనీది ఇస్తారు?",
        ],
    ),
    (
        "internship",
        "Talora Analytics: Internship Notice INT-22",
        [
            (
                "INT-22 invites third-year B.Tech students in computing "
                "or electronics to a six-week data operations internship"
                " at Talora Analytics. Applicants need a CGPA of at leas"
                "t 7.00 and no active backlogs. The advertised role is d"
                "ata operations, not software development."
            ),
            (
                "Applicants must be available on site for all six weeks."
                " Remote participation is not offered. A laboratory exam"
                "ination may justify up to two approved absence days, bu"
                "t the internship end date will not be extended. A colle"
                "ge nomination is required in addition to the online for"
                "m."
            ),
            (
                "Item | Provision\nMonthly stipend | INR 12000\nTravel rei"
                "mbursement | None\nLunch on working days | Included\nComp"
                "letion certificate | After supervisor approval"
            ),
            (
                "The online form and college nomination must arrive by 2"
                "0 April 2027. Interviews run from 27 to 29 April. The i"
                "nternship runs from 10 May to 18 June 2027. Application"
                "s submitted after the deadline will not be considered."
            ),
        ],
        [
            "INT-22 किस वर्ष के छात्रों के लिए है और न्यूनतम CGPA क्या है?",
            "ఇంటి నుంచే internship చేయవచ్చా, లేక మొత్తం six weeks officeలో ఉండాలా?",
            "When do applications close, and what are the internship start and end dates?",
            (
                "మూడో సంవత్సరం ఎలక్ట్రానిక్స్\u200cలో 7.2 సీజీపీఏ, బ్యాక్\u200cలాగ"
                "్\u200cలు లేవు. కాలేజీ నామినేషన్ లేకుండా ఫారం మాత్రమే పంపితే"
                " సరిపోతుందా?"
            ),
            "क्या मासिक स्टाइपेंड के अलावा यात्रा का पैसा मिलता है?",
            "Internship తర్వాత permanent job salary ఎంత ఉంటుంది?",
        ],
    ),
    (
        "scheme",
        "Fictional Aroha District: Skill Access Scheme GS-31",
        [
            (
                "GS-31 is a fictional skill-training scheme of the imagi"
                "nary Aroha District Council. Applicants must be distric"
                "t residents aged 18 to 30 inclusive, with annual househ"
                "old income of at most INR 180000. The scheme pays appro"
                "ved training fees, not an unrestricted cash benefit."
            ),
            (
                "Registered apprentices are not eligible while their app"
                "renticeship is active. Applicants with a certified disa"
                "bility may be up to 35 years old; residency and income "
                "rules still apply. A previous short workshop does not c"
                "ount as an apprenticeship."
            ),
            (
                "Training track | Fee support ceiling\nSolar equipment ma"
                "intenance | INR 18000\nOffice data processing | INR 1200"
                "0\nTailoring | INR 10000"
            ),
            (
                "Applications open on 1 August 2027 and close on 31 Augu"
                "st 2027. Submit residency proof, age proof and an incom"
                "e certificate issued within the previous six months. Se"
                "lection lists are scheduled for 15 September 2027."
            ),
        ],
        [
            "What does GS-31 pay for, and what are its normal age and income limits?",
            ("ఇంతకుముందు చిన్న వర్క్\u200cషాప్ చేశాను. దానిని అప్రెంటిస్\u200cషిప్\u200cగా పరిగణించి నన్ను తిరస్కరిస్తారా?"),
            "आवेदन की आखिरी तारीख क्या है और आय प्रमाणपत्र कितना पुराना हो सकता है?",
            (
                "Disability certificate ఉన్న 33-year-old residentకి inco"
                "me 170000 అయితే GS-31 age exception వర్తిస్తుందా?"
            ),
            ("Which training track has the highest fee-support ceiling, and what is that amount?"),
            "ఈ పథకానికి జాతీయ గుర్తింపు కార్డు యొక్క ఏ చివరి నాలుగు అంకెలు అవసరం?",
        ],
    ),
    (
        "offer",
        "Velora Systems: Fictional Offer OF-204",
        [
            (
                "Offer OF-204 appoints fictional candidate Kiran Veda as"
                " a Junior Quality Analyst at Velora Systems. The work l"
                "ocation is the imaginary city of Neralis. The offer is "
                "conditional on degree completion and satisfactory verif"
                "ication of submitted qualifications."
            ),
            (
                "Probation lasts six months from joining. During probati"
                "on either party must give 15 calendar days' notice; aft"
                "er confirmation the notice period is 60 calendar days. "
                "Remote work requires written manager approval and is no"
                "t an entitlement in the offer."
            ),
            (
                "Monthly component | INR\nBasic pay | 24000\nHousing allow"
                "ance | 9600\nTransport allowance | 2400\nGross before ded"
                "uctions | 36000"
            ),
            (
                "Accept the offer by 10 July 2027 and join on 2 August 2"
                "027. A request to defer joining must reach HR before 20"
                " July 2027 and requires written approval. Acceptance al"
                "one does not approve a deferred joining date."
            ),
        ],
        [
            "OF-204 में पद और नियुक्ति से पहले पूरी होने वाली शर्तें क्या हैं?",
            "Offer accept చేశాను; ఇంటి నుంచి పని చేయడం automatic rightనా?",
            (
                "When must the offer be accepted, and what is the deadli"
                "ne to request deferred joining?"
            ),
            ("డిగ్రీ పూర్తి కాలేదు. ఆఫర్ అంగీకరిస్తే షరతు తొలగిపోతుందా, చేరిన తర్వాత ప్రొబేషన్ ఎంతకాలం?"),
            "कटौतियों से पहले मासिक कुल वेतन कितना है, और परिवहन भत्ता कितना है?",
            "ఈ offerలో exact take-home salary after tax ఎంత?",
        ],
    ),
    (
        "research",
        "Veyara Research Office: Pilot Protocol RP-08",
        [
            (
                "RP-08 proposes a fictional pilot study comparing two ca"
                "mpus water-saving messages. Sixty volunteer students wi"
                "ll be randomly assigned to message A or B. The main out"
                "come is self-reported tap-use duration over two weeks; "
                "the pilot does not measure actual water volume."
            ),
            (
                "Participation requires age 18 or above and written cons"
                "ent. Students may withdraw without academic penalty. Vo"
                "lunteers enrolled in the investigator's assessed course"
                " are excluded to reduce pressure to participate. Only a"
                "ggregated findings may appear in public reports."
            ),
            (
                "Study group | Target volunteers | Observation period\nMe"
                "ssage A | 30 | 14 days\nMessage B | 30 | 14 days\nTotal |"
                " 60 | 14 days"
            ),
            (
                "Ethics approval must be recorded before recruitment beg"
                "ins on 5 September 2027. Recruitment closes on 12 Septe"
                "mber; observation starts on 15 September and ends on 28"
                " September 2027. These are proposed dates, not complete"
                "d study results."
            ),
        ],
        [
            "Under RP-08, what is measured and how many volunteers are planned?",
            "మధ్యలో అధ్యయనం నుంచి తప్పుకుంటే నా అకడమిక్ ఫలితాలకు నష్టం కలుగుతుందా?",
            "भर्ती और अवलोकन की प्रस्तावित तारीखें क्या हैं?",
            (
                "18+ studentగా consent ఇవ్వగలను, కానీ investigator asses"
                "sed courseలో ఉన్నాను; RP-08లో volunteer కావచ్చా?"
            ),
            (
                "How many participants are assigned to each message, and"
                " for how long are they observed?"
            ),
            "ఈ అధ్యయనం పూర్తయ్యాక నిజంగా ఎన్ని లీటర్ల నీరు ఆదా అయింది?",
        ],
    ),
    (
        "policy",
        "Nirava College: Research Data Policy DP-16",
        [
            (
                "DP-16 governs research data held by Nirava College depa"
                "rtments. Identifiable interview recordings must be stor"
                "ed in the restricted research vault. Anonymised transcr"
                "ipts may be shared for approved research, but pseudonym"
                "ised transcripts remain restricted if a re-identificati"
                "on key exists."
            ),
            (
                "External sharing requires participant consent that cove"
                "rs the proposed use and approval from the data steward."
                " Public-interest purpose alone does not remove these re"
                "quirements. Legally mandated retention suspends ordinar"
                "y deletion until the legal hold is released."
            ),
            (
                "Record class | Standard retention\nIdentifiable audio | "
                "12 months after transcription\nAnonymised transcript | 5"
                " years after project closure\nConsent forms | 7 years af"
                "ter project closure"
            ),
            (
                "Departments must submit their first data inventory by 1"
                "5 October 2027. The steward reviews access permissions "
                "every six months. A suspected data exposure must be rep"
                "orted within 24 hours of discovery, even if the full sc"
                "ope is not yet known."
            ),
        ],
        [
            "DP-16 में pseudonymised और anonymised transcript की पहुँच के नियम अलग कैसे हैं?",
            ("Research public interest కోసం అయితే participant permission లేకుండా బయట share చేయవచ్చా?"),
            (
                "When is the first data inventory due, and how soon must"
                " a suspected exposure be reported?"
            ),
            (
                "గుర్తింపు కీ ఇంకా ఉన్న ట్రాన్స్\u200cక్రిప్ట్\u200cను బయట పరిశోధక"
                "ుడికి ఇవ్వాలంటే ఏ నిల్వ స్థాయి, ఏ అనుమతులు వర్తిస్తాయి?"
            ),
            ("परियोजना बंद होने के बाद सहमति पत्र और anonymised transcript कितने वर्ष रखने हैं?"),
            "Research vault encryption algorithm పేరు ఏమిటి?",
        ],
    ),
    (
        "fees",
        "Veyara Accounts Office: Fee Schedule FS-12",
        [
            (
                "FS-12 applies to semester-one fees for the 2027 B.Tech "
                "intake. Tuition and laboratory fees are recurring semes"
                "ter charges. The caution deposit is paid once on admiss"
                "ion and is refundable after clearance of dues; it is no"
                "t a tuition discount."
            ),
            (
                "Approved scholarship recipients may defer only the tuit"
                "ion portion until the scholarship is credited. Laborato"
                "ry and registration fees remain due on the normal date."
                " The refundable caution deposit cannot be used to pay o"
                "utstanding tuition while the student is enrolled."
            ),
            (
                "Charge | INR\nTuition | 42000\nLaboratory | 6000\nRegistra"
                "tion | 1500\nRefundable caution deposit | 5000\nTotal pay"
                "able on admission | 54500"
            ),
            (
                "Pay semester-one fees by 25 July 2027. A flat late fee "
                "of INR 500 applies from 26 July through 2 August. Payme"
                "nts after 2 August require accounts-office approval; pa"
                "ying the late fee does not extend this approval window."
            ),
        ],
        [
            ("Which FS-12 charge is a one-time refundable payment rather than recurring tuition?"),
            "స్కాలర్‌షిప్ ఇంకా జమ కాలేదు. అన్ని ఫీజులూ వాయిదా వేయవచ్చా?",
            "बिना विलंब शुल्क भुगतान की आखिरी तारीख क्या है, और देर होने पर कितना शुल्क है?",
            ("Caution deposit refundable కాబట్టి చదువుతున్నప్పుడే దాన్ని tuition duesకి adjust చేయవచ్చా?"),
            "What is the admission total, and how much of it is the refundable deposit?",
            "కార్డు ద్వారా చెల్లిస్తే బ్యాంకు ఎంత సర్వీస్ ఛార్జ్ తీసుకుంటుంది?",
        ],
    ),
    (
        "calendar",
        "Nirava Academic Office: Calendar CAL-03",
        [
            (
                "CAL-03 is the provisional autumn 2027 calendar for Nira"
                "va College. Teaching starts on 4 August 2027. Laborator"
                "y groups follow their assigned slots; a lecture holiday"
                " does not automatically cancel a separately scheduled a"
                "ssessment."
            ),
            (
                "A missed laboratory assessment may be rescheduled only "
                "for certified illness or an approved institutional even"
                "t. The student must notify the course coordinator withi"
                "n two working days. Personal travel is not an approved "
                "reason for a make-up assessment."
            ),
            (
                "Event | Date | Time\nOrientation | 2 August 2027 | 09:00"
                "-12:00\nMid-semester test | 20 September 2027 | 10:00-12"
                ":00\nProject review | 18 October 2027 | 14:00-17:00\nSeme"
                "ster-end examination | 22 November 2027 | 09:00-12:00"
            ),
            (
                "Course registration closes on 8 August 2027. Timetable "
                "clashes must be reported by 10 August. Requests to chan"
                "ge laboratory groups close on 12 August, subject to ava"
                "ilable capacity. A group-change request does not excuse"
                " attendance in the original group."
            ),
        ],
        [
            (
                "CAL-03 के अनुसार पढ़ाई कब शुरू होगी और क्या lecture hol"
                "iday से assessment भी रद्द हो जाता है?"
            ),
            "Personal trip వల్ల lab test miss అయితే make-up assessment దొరుకుతుందా?",
            (
                "What are the deadlines for reporting a clash and reques"
                "ting a laboratory-group change?"
            ),
            (
                "లెక్చర్ సెలవు రోజున ల్యాబ్ పరీక్ష ఉంది; అనారోగ్యంతో రాల"
                "ేకపోతే పరీక్ష రద్దయినట్లేనా, లేక సమన్వయకర్తకు ఎప్పటిలో "
                "తెలియజేయాలి?"
            ),
            "Project review किस तारीख को और कितने बजे से कितने बजे तक है?",
            "Mid-semester test ఏ room numberలో జరుగుతుంది?",
        ],
    ),
    (
        "circular",
        "Veyara Registrar: Certificate Circular ADM-41",
        [
            (
                "ADM-41 distinguishes three documents issued by the Veya"
                "ra registrar. A bonafide certificate confirms current e"
                "nrolment; a transcript lists grades; a course-completio"
                "n letter confirms that academic requirements are met bu"
                "t is not the final degree certificate."
            ),
            (
                "Students with unpaid library dues may obtain a bonafide"
                " certificate but cannot collect a course-completion let"
                "ter until clearance is recorded. A transcript may be se"
                "nt directly to another institution on written authorisa"
                "tion. A friend cannot collect it without signed authori"
                "sation and identification."
            ),
            (
                "Service | Fee | Normal processing\nBonafide certificate "
                "| INR 100 | 2 working days\nTranscript set | INR 500 | 7"
                " working days\nCourse-completion letter | INR 200 | 3 wo"
                "rking days"
            ),
            (
                "The certificate counter accepts applications from 10:00"
                " to 15:00 on working days. It will be closed on 9 Septe"
                "mber 2027 for record maintenance. Requests received aft"
                "er 15:00 are logged on the next working day."
            ),
        ],
        [
            "Under ADM-41, which document proves enrolment rather than listing grades?",
            "లైబ్రరీ బకాయి ఉంటే ప్రస్తుతం చదువుతున్నానని చూపించే సర్టిఫికెట్ కూడా ఆపేస్తారా?",
            "प्रमाणपत्र काउंटर कब तक आवेदन लेता है और सितंबर में किस दिन बंद रहेगा?",
            (
                "Course-completion letter final degreeతో sameనా, library"
                " dues pending ఉంటే collect చేయవచ్చా?"
            ),
            "What fee and normal processing time apply to one transcript set?",
            "రిజిస్ట్రార్ వ్యక్తిగత మొబైల్ నంబరు ఏమిటి?",
        ],
    ),
    (
        "employment",
        "Talora People Office: Leave Policy LP-07",
        [
            (
                "LP-07 applies to confirmed employees of Talora Analytic"
                "s. Annual leave is 18 working days per calendar year, c"
                "redited monthly. Trainees follow their training agreeme"
                "nt instead. Unused annual leave is distinct from compen"
                "satory time earned for approved holiday work."
            ),
            (
                "Up to six unused annual-leave days may be carried into "
                "the next year and must be used by 31 March. Compensator"
                "y time expires 60 days after it is earned and cannot be"
                " carried under the annual-leave rule. Managers must app"
                "rove leave before travel bookings are made."
            ),
            (
                "Leave type | Annual entitlement | Evidence\nAnnual leave"
                " | 18 working days | Prior approval\nSick leave | 8 work"
                "ing days | Medical note after 2 consecutive days\nPerson"
                "al leave | 4 working days | Prior approval"
            ),
            (
                "Submit requests for three or more consecutive annual-le"
                "ave days at least seven calendar days before the first "
                "day off. Emergency sick leave must be reported by 10:00"
                " on the first day of absence. HR publishes carry-forwar"
                "d balances on 10 January each year."
            ),
        ],
        [
            "LP-07 किन कर्मचारियों पर लागू होता है और वार्षिक छुट्टी कितनी है?",
            "Holiday workకి వచ్చిన comp-offని annual leaveలా next yearకి carry చేయవచ్చా?",
            "How much advance notice is required for three consecutive annual-leave days?",
            ("నేను ట్రైనీని. LP-07లోని 18 రోజుల సెలవు, ఆరు రోజుల క్యారీ ఫార్వర్డ్ నాకు ఆటోమేటిక్\u200cగా వర్తిస్తాయా?"),
            ("लगातार तीन दिन बीमार रहने पर कौन-सा प्रमाण चाहिए और साल में कितने sick-leave दिन हैं?"),
            "Unused leave encashmentలో ఒక్క రోజుకి ఎంత డబ్బు వస్తుంది?",
        ],
    ),
]


def build():
    if (ROOT / (VERSION + ".json")).exists() or (ROOT / (VERSION + "-corpus.md")).exists():
        raise FileExistsError("Benchmark assets already exist; never overwrite reviewer edits.")
    corpus = "# Fictional benchmark documents — all policies and entities are synthetic\n\n"
    data = dict(
        version=VERSION,
        label_status="draft_unreviewed",
        pipeline_version="benchmark-v1",
        schema_version=1,
        grade_scale={"0": "irrelevant", "1": "partially relevant", "2": "highly relevant"},
        documents=[],
        queries=[],
    )
    for number, (key, title, passages, questions) in enumerate(DOCUMENTS):
        doc = dict(id=key, title=title, language="en", synthetic=True, chunks=[])
        corpus += f"## {key}: {title}\n\n"
        for ordinal, passage in enumerate(passages):
            corpus += f"### {key}-section-{ordinal + 1}\n\n"
            start = len(corpus)
            corpus += passage
            end = len(corpus)
            corpus += "\n\n"
            chunk_id = hashlib.sha256(
                f"{VERSION}\n{key}\n{ordinal}\n{passage}".encode()
            ).hexdigest()
            doc["chunks"].append(
                dict(
                    id=chunk_id,
                    label=f"{key}-c{ordinal + 1}",
                    text=passage,
                    ordinal=ordinal,
                    source_kind="table" if ordinal == 2 else "paragraph",
                    source_index=ordinal + 1,
                    page_number=None,
                    source_ref=dict(path=VERSION + "-corpus.md", start=start, end=end),
                )
            )
        data["documents"].append(doc)
        for i, question in enumerate(questions):
            positives = (
                {0: 2}
                if i == 0
                else {1: 2}
                if i == 1
                else {3: 2}
                if i == 2
                else {0: 1, 1: 1}
                if i == 3
                else {2: 2}
                if i == 4
                else {}
            )
            category = [
                "reference_keyword",
                "semantic_paraphrase" if number % 2 == 0 else "terminology_mismatch",
                "numerical_date",
                "multi_condition",
                "table_evidence",
                "no_evidence",
            ][i]
            relevance = {c["id"]: positives.get(j, 0) for j, c in enumerate(doc["chunks"])}
            explanation = [
                "States the referenced rule and the requested scope or requirement.",
                ("States the exception or permission needed to answer the paraphrased question."),
                "Provides the requested deadline, time window or procedure.",
                (
                    "Provides one necessary part of the combined scope-and-e"
                    "xception answer; the other passage is also required."
                ),
                "The table cells contain the requested amounts, dates or service provisions.",
                "",
            ][i]
            evidence = [
                dict(
                    chunk_id=doc["chunks"][j]["id"],
                    quote=doc["chunks"][j]["text"],
                    source_ref=doc["chunks"][j]["source_ref"],
                    explanation=explanation,
                )
                for j in positives
            ]
            data["queries"].append(
                dict(
                    id=f"{key}-q{i + 1:02}",
                    document_id=key,
                    language=["en", "te", "hi", "mixed"][(number * 6 + i) % 4],
                    category=category,
                    text=question,
                    relevance=relevance,
                    expected_relevant_chunk_ids=[doc["chunks"][j]["id"] for j in positives],
                    no_evidence=i == 5,
                    no_evidence_reason=(
                        "The selected document does not state the requested fact; "
                        "no answer should be inferred from another document or general knowledge."
                    )
                    if i == 5
                    else None,
                    evidence=evidence,
                    review=dict(
                        status="draft_unreviewed",
                        reviewer=None,
                        reviewed_at=None,
                        notes="Generated wording and relevance judgments require human review.",
                        history=[],
                    ),
                )
            )
    ROOT.mkdir(parents=True, exist_ok=True)
    (ROOT / (VERSION + "-corpus.md")).write_text(corpus, encoding="utf-8", newline="\n")
    (ROOT / (VERSION + ".json")).write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    build()
