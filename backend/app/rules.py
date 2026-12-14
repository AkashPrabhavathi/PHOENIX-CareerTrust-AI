import re

# Each rule: keywords to search for, warning title, reason, risk points
SCAM_RULES = [
    {
        "id": "registration_fee",
        "keywords": ["registration fee", "reg fee", "pay to register", "registration charge", "registration amount", "joining fee", "enrollment fee", "enrolment fee", "seat fee", "seat booking fee", "seat amount"],
        "title": "Registration Fee Requested",
        "reason": "Legitimate companies do not usually charge students a fee to register for a job or internship.",
        "points": 25,
    },
    {
        "id": "processing_fee",
        "keywords": ["processing fee", "processing charge", "processing amount", "file charge", "documentation fee", "documentation charge", "kit fee", "id card fee", "onboarding fee", "onboarding charge"],
        "title": "Processing Fee Requested",
        "reason": "Asking for a processing fee before hiring is a common scam tactic.",
        "points": 20,
    },
    {
        "id": "training_fee",
        "keywords": ["training fee", "pay for training", "training charge", "training amount", "course fee", "course charge", "certification fee", "laptop fee", "software fee", "material fee"],
        "title": "Training Fee Requested",
        "reason": "Genuine employers usually do not charge candidates for training.",
        "points": 20,
    },
    {
        "id": "security_deposit",
        "keywords": ["security deposit", "refundable deposit", "deposit amount", "deposit fee", "pay deposit", "advance payment", "advance amount", "token amount", "token money", "booking amount", "caution money"],
        "title": "Security Deposit Requested",
        "reason": "Requesting a refundable or non-refundable deposit before joining is a red flag.",
        "points": 25,
    },
    {
        "id": "payment_request",
        "keywords": [
            "pay 100", "pay 200", "pay 300", "pay 400", "pay 500", "pay 1000", "pay 2000", "pay 3000", "pay 5000",
            "pay 1k", "pay 2k", "pay 3k", "pay 5k", "pay 10k", "pay 15k", "pay 20k",
            "pay rs", "pay rs.", "pay ₹", "pay inr", "pay rupees", "pay money", "pay amount", "pay the amount",
            "send money", "send rs", "send ₹", "transfer money", "transfer amount", "transfer rs", "transfer ₹",
            "make payment", "make a payment", "deposit money", "deposit rs", "deposit ₹", "pay upfront", "upfront payment",
            "pay first", "pay now", "pay via upi", "pay through upi", "upi payment", "pay on upi", "gpay", "phonepe", "paytm",
        ],
        "title": "Payment Requested",
        "reason": "A real job or internship never asks you to pay money to get hired. Any demand for payment is a major scam sign.",
        "points": 30,
    },
    {
        "id": "payment_before_interview",
        "keywords": ["pay before interview", "payment to confirm interview", "pay to confirm", "pay to confirm seat", "pay to secure", "pay to reserve", "pay to book", "pay to get", "pay to unlock"],
        "title": "Payment Requested Before Interview",
        "reason": "Being asked to pay before even being interviewed is highly suspicious.",
        "points": 30,
    },
    {
        "id": "guaranteed_job",
        "keywords": ["guaranteed job", "100% job guarantee", "guaranteed placement", "guaranteed selection", "job guaranteed", "100% placement", "guaranteed salary", "guaranteed income", "assured job", "assured placement", "100% selection", "100% guaranteed"],
        "title": "Guaranteed Job Claim",
        "reason": "No genuine recruiter can guarantee a job without an interview or evaluation process.",
        "points": 20,
    },
    {
        "id": "immediate_selection",
        "keywords": [
            "immediate selection", "selected without interview", "no interview required", "instant selection",
            "you are selected", "you have been selected", "you're selected", "you are hired", "you have been hired",
            "congratulations you are selected", "congratulation you are selected", "congratulations, you are selected",
            "congrats you are selected", "selected for the position", "selected for full stack", "selected for internship",
            "selected for the job", "direct selection", "no interview", "without interview", "without any interview",
            "no test required", "no test needed", "skip the interview", "hired directly", "selected directly",
        ],
        "title": "Immediate Selection Without Interview",
        "reason": "Skipping the interview process entirely is unusual for legitimate hiring.",
        "points": 20,
    },
    {
        "id": "urgent_payment",
        "keywords": [
            "pay immediately", "urgent payment", "pay within 24 hours", "limited time offer", "act now",
            "secure your seat", "secure your position", "secure your spot", "reserve your seat", "reserve your spot",
            "book your seat", "hurry", "last chance", "only today", "today only", "expires today", "offer expires",
            "limited seats", "only few seats", "seats are limited", "seat is limited", "urgent", "immediately respond",
            "respond immediately", "respond within", "within 24 hours", "within 2 hours", "within 1 hour",
            "otherwise you won't", "otherwise you will not", "otherwise you wont", "or you will lose", "or you lose",
            "you will lose", "you'll lose", "or you will miss", "miss this opportunity", "last opportunity",
        ],
        "title": "Urgent Payment Pressure",
        "reason": "Scammers often create urgency to pressure victims into paying before they can think it through.",
        "points": 20,
    },
    {
        "id": "otp_request",
        "keywords": [
            "share your otp", "send otp", "otp verification", "provide otp",
            "tell otp", "tell me otp", "tell your otp", "tell the otp", "tell us otp",
            "give otp", "give me otp", "give your otp", "share otp", "share the otp", "sharing otp",
            "send your otp", "send me otp", "send the otp", "forward otp", "reply with otp", "reply otp",
            "enter otp", "enter the otp", "type otp", "otp for seat", "otp for secure", "otp for verification",
            "otp for confirmation", "otp to confirm", "otp to secure", "otp to verify", "otp code", "one time password",
        ],
        "title": "OTP Request",
        "reason": "No legitimate employer will ever ask for an OTP. This is a major red flag.",
        "points": 35,
    },
    {
        "id": "sensitive_info_request",
        "keywords": [
            "aadhaar number", "pan card number", "bank account number", "share your password", "cvv", "debit card number", "credit card number",
            "aadhar number", "aadhaar card", "aadhar card", "aadhaar details", "aadhar details", "send aadhaar", "send aadhar", "share aadhaar", "share aadhar",
            "pan card", "pan number", "send pan", "share pan", "pan details", "bank details", "account details", "bank passbook",
            "passbook", "ifsc code", "upi pin", "atm pin", "card pin", "mpin", "net banking password", "internet banking password",
            "passport copy", "send passport", "share passport", "driving licence", "voter id", "password", "login details", "login credentials",
        ],
        "title": "Sensitive Personal Information Requested",
        "reason": "Legitimate employers do not need Aadhaar, PAN, bank details, or passwords before hiring.",
        "points": 35,
    },
    {
        "id": "personal_email",
        "keywords": ["@gmail.com", "@yahoo.com", "@outlook.com", "@hotmail.com", "@rediffmail.com", "@ymail.com", "@live.com", "@aol.com", "@protonmail.com", "@icloud.com"],
        "title": "Personal Email Domain Used by Recruiter",
        "reason": "Genuine company recruiters usually contact through an official company email domain, not a personal Gmail/Yahoo/Outlook address.",
        "points": 15,
    },
    {
        "id": "unofficial_platform_pressure",
        "keywords": [
            "contact us on telegram", "message on whatsapp only", "chat on telegram", "reach us only on whatsapp",
            "contact on telegram", "contact via telegram", "message us on telegram", "telegram only", "whatsapp only",
            "contact on whatsapp", "message on whatsapp", "reach us on whatsapp", "join telegram", "join our telegram",
            "join whatsapp group", "join our whatsapp group", "dm us", "dm me", "inbox me", "private message",
        ],
        "title": "Pressure to Move to Unofficial Platform",
        "reason": "Being pushed to communicate only through unofficial channels like Telegram/WhatsApp instead of official email can indicate a scam.",
        "points": 15,
    },
    {
        "id": "shortened_link",
        "keywords": ["bit.ly", "tinyurl", "t.co/", "cutt.ly", "shorturl", "is.gd", "rebrand.ly", "goo.gl", "ow.ly", "rb.gy"],
        "title": "Suspicious or Shortened Link",
        "reason": "Shortened links can hide the real destination and are often used in phishing scams.",
        "points": 15,
    },
    {
        "id": "task_based_scam",
        "keywords": [
            "task based job", "task-based job", "task based work", "task-based work", "like and earn", "like & earn",
            "youtube like", "rating task", "review task", "complete tasks", "daily tasks earn", "earn per task",
            "work from home earn", "earn daily", "earn ₹", "earn rs", "earn per day", "commission per task",
            "unlock earnings", "unlock your earnings", "unlock ₹", "withdraw earnings", "withdrawal fee", "withdraw your money",
        ],
        "title": "Task-Based Earning Scam Pattern",
        "reason": "Task-based jobs that ask you to pay first to unlock earnings or withdrawals are a well-known scam pattern.",
        "points": 30,
    },
    {
        "id": "crypto_or_investment",
        "keywords": ["crypto", "bitcoin", "usdt", "forex trading", "invest and earn", "double your money", "trading profit", "guaranteed returns"],
        "title": "Investment or Crypto Lure",
        "reason": "Job offers that involve investing money or crypto returns are commonly used in financial fraud.",
        "points": 25,
    },
    {
        "id": "fake_hr_claim",
        "keywords": ["hr team will call", "our hr will contact", "hr manager will call", "official hr team", "we are a reputed company", "reputed mnc", "leading mnc", "fortune 500 company"],
        "title": "Unverifiable Company Claim",
        "reason": "Scammers often claim to be a reputed company or an HR team without any verifiable details. Always check the company independently.",
        "points": 10,
    },
    {
        "id": "vague_work",
        "keywords": ["data entry work", "online data entry", "copy paste work", "simple typing job", "easy work from home", "no experience needed", "no skill required", "no qualification required", "any graduate can apply"],
        "title": "Vague or Too-Easy Job Description",
        "reason": "Vague job descriptions with high pay and no skill requirement are a common scam sign.",
        "points": 10,
    },
]


def detect_scam_signals(job_text: str):
    """
    Scans the job_text for scam keywords and returns matched warnings.
    Returns a list of dicts: title, reason, evidence, points
    """
    text_lower = job_text.lower()
    warnings = []

    for rule in SCAM_RULES:
        for keyword in rule["keywords"]:
            if keyword.lower() in text_lower:
                # find the actual sentence/snippet containing the keyword for evidence
                evidence = extract_evidence(job_text, keyword)
                warnings.append({
                    "id": rule["id"],
                    "title": rule["title"],
                    "reason": rule["reason"],
                    "evidence": evidence,
                    "points": rule["points"],
                })
                break

    return warnings


def extract_evidence(text: str, keyword: str) -> str:
    """
    Returns a short snippet of text around the matched keyword.
    """
    index = text.lower().find(keyword.lower())
    if index == -1:
        return keyword
    start = max(0, index - 20)
    end = min(len(text), index + len(keyword) + 20)
    snippet = text[start:end].strip()
    return f"...{snippet}..."


def calculate_risk_score(warnings):
    """
    Adds up points from all matched warnings, capped at 100.
    """
    total = sum(w["points"] for w in warnings)
    return min(total, 100)


def get_risk_level(score: int) -> str:
    if score <= 30:
        return "Low Risk"
    elif score <= 60:
        return "Needs Verification"
    elif score <= 80:
        return "High Risk"
    else:
        return "Very High Risk"

def detect_sensitive_info(job_text: str):
    """
    Detects if the JOB TEXT itself is asking the student to share sensitive info.
    (This is different from scam rules - this specifically flags requests for
    Aadhaar, PAN, bank details, OTP, passwords, card numbers.)
    """
    sensitive_patterns = [
        {"label": "Aadhaar Number", "pattern": r'\b\d{4}\s?\d{4}\s?\d{4}\b'},
        {"label": "PAN Number", "pattern": r'\b[A-Z]{5}\d{4}[A-Z]\b'},
        {"label": "Bank Account Number", "pattern": r'\b\d{9,18}\b'},
        {"label": "OTP", "pattern": r'\botp\b'},
        {"label": "Password", "pattern": r'\bpassword\b'},
        {"label": "Card Number", "pattern": r'\b\d{4}[- ]?\d{4}[- ]?\d{4}[- ]?\d{4}\b'},
    ]

    detected = []
    text_lower = job_text.lower()

    for item in sensitive_patterns:
        if re.search(item["pattern"], text_lower, re.IGNORECASE):
            detected.append(item["label"])

    if detected:
        return {
            "sensitive_data_requested": True,
            "types_detected": detected,
            "warning": "This message appears to request sensitive personal information. Never share Aadhaar, PAN, bank details, OTP, passwords, or card numbers with an unverified recruiter.",
        }

    return {
        "sensitive_data_requested": False,
        "types_detected": [],
        "warning": "No direct request for sensitive personal information was detected in this text. Still remain cautious.",
    }
