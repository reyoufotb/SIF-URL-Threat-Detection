
import re
from difflib import SequenceMatcher


# Saudi Domain Registry
# Each entry: organization, aliases, official domains

ORGANIZATIONS = [

    # BANKING

    ("Al Rajhi Bank",
     ("alrajhi", "الراجحي"),
     ("alrajhibank.com.sa",)),

    ("Saudi National Bank",
     ("alahli", "snb", "الاهلي"),
     ("alahli.com", "alahlionline.com")),

    ("Riyad Bank",
     ("riyadbank", "riyadhbank"),
     ("riyadbank.com",)),

    ("Saudi Awwal Bank",
     ("sab", "sabb", "alawwal"),
     ("sab.com",)),

    ("Banque Saudi Fransi",
     ("bsf", "saudifransi"),
     ("bsf.sa",)),

    ("Alinma Bank",
     ("alinma", "الانماء"),
     ("alinma.com",)),

    ("Arab National Bank",
     ("anb", "arabbank"),
     ("anb.com.sa",)),

    ("Bank Albilad",
     ("albilad", "البلاد"),
     ("bankalbilad.com", "bankalbilad.com.sa")),

    ("Bank AlJazira",
     ("aljazira", "aljazeera"),
     ("bankaljazira.com", "aljazirabank.com.sa")),

    ("Saudi Investment Bank",
     ("saib", "saudiinvestmentbank"),
     ("saib.com", "saib.com.sa")),

    ("Gulf International Bank",
     ("gib", "gulfbank"),
     ("gib.com",)),

    ("STC Bank",
     ("stcbank",),
     ("stcbank.com.sa",)),

    ("D360 Bank",
     ("d360",),
     ("d360.com",)),

    ("Vision Bank",
     ("visionbank",),
     ("visionbank.com.sa",)),


    # GOVERNMENT AND PUBLIC SERVICES

    ("Absher", ("absher", "ابشر", "أبشر"),
     ("absher.sa",)),

    ("Nafath", ("nafath", "نفاذ"),
     ("iam.gov.sa",)),

    ("Najiz", ("najiz", "ناجز"),
     ("najiz.sa",)),

    ("Qiwa", ("qiwa", "قوى"),
     ("qiwa.sa",)),

    ("Ejar", ("ejar", "ايجار"),
     ("ejar.sa",)),

    ("Etimad", ("etimad", "اعتماد"),
     ("etimad.sa",)),

    ("GOSI", ("gosi",),
     ("gosi.gov.sa",)),

    ("ZATCA", ("zatca",),
     ("zatca.gov.sa",)),

    ("Saudi Business Center", ("saudibusiness",),
     ("business.sa",)),

    ("HRSD", ("hrsd",),
     ("hrsd.gov.sa",)),

    ("Ministry of Commerce", ("mc",),
     ("mc.gov.sa",)),

    ("Ministry of Interior", ("moi",),
     ("moi.gov.sa",)),

    ("Ministry of Justice", ("moj",),
     ("moj.gov.sa",)),

    ("Ministry of Health", ("moh", "sehhaty"),
     ("moh.gov.sa",)),

    ("Ministry of Education", ("moe",),
     ("moe.gov.sa",)),

    ("Balady", ("balady", "بلدي"),
     ("balady.gov.sa",)),

    ("Musaned", ("musaned", "مساند"),
     ("musaned.com.sa",)),

    ("Ehsan", ("ehsan", "ihsan"),
     ("ehsan.sa",)),

    ("Sakani", ("sakani", "سكني"),
     ("sakani.sa",)),

    ("SDAIA", ("sdaia",),
     ("sdaia.gov.sa",)),

    ("Seha", ("seha",),
     ("seha.sa",)),

    ("National Platform", ("govsa",),
     ("my.gov.sa",)),

    ("Tawakkalna", ("tawakkalna", "توكلنا"),
     ("ta.sdaia.gov.sa",)),

    ("Jadarat", ("jadarat", "جدارات"),
     ("jadarat.sa",)),

    ("Madrasati", ("madrasati", "مدرستي"),
     ("madrasati.sa",)),

    ("Noor", ("noor",),
     ("noor.moe.gov.sa",)),

    ("Nusuk", ("nusuk", "نسك"),
     ("nusuk.sa",)),

    ("Saudi Central Bank", ("sama",),
     ("sama.gov.sa",)),

    ("National Cybersecurity Authority", ("nca",),
     ("nca.gov.sa",)),

    ("Transport General Authority", ("tga",),
     ("tga.gov.sa",)),

    ("Communications and Technology Commission", ("cst",),
     ("cst.gov.sa",)),


    # SHIPPING AND DELIVERY

    ("Saudi Post SPL", ("spl", "splonline"),
     ("splonline.com.sa",)),

    ("SMSA Express", ("smsa", "smsaexpress"),
     ("smsaexpress.com",)),

    ("Naqel Express", ("naqel", "ناقل"),
     ("naqelexpress.com",)),

    ("Aramex", ("aramex",),
     ("aramex.com",)),

    ("DHL", ("dhl",),
     ("dhl.com",)),

    ("FedEx", ("fedex",),
     ("fedex.com",)),

    ("UPS", ("ups",),
     ("ups.com",)),

    ("J&T Express", ("jtexpress",),
     ("jtexpress.me", "jtexpress-sa.com")),

    ("iMile", ("imile",),
     ("imile.com",)),

    ("AJEX", ("ajex", "aj-ex"),
     ("aj-ex.com",))
]


def check_impersonation(host):

    host = host.lower().rstrip(".")

    try:
        readable_host = host.encode("ascii").decode("idna")
    except UnicodeError:
        readable_host = host

    tokens = re.findall(r"[^\W_]+", readable_host)

    findings = []

    for name, aliases, domains in ORGANIZATIONS:

        official_match = any(
            host == domain or host.endswith("." + domain)
            for domain in domains
        )

        if official_match:
            continue

        direct_match = any(
            alias == token
            or (len(alias) >= 5 and alias in token)
            for alias in aliases
            for token in tokens
        ) or any(
            "-" in alias and alias in readable_host
            for alias in aliases
        )

        similar_match = any(
            SequenceMatcher(None, alias, token).ratio() >= 0.85
            for alias in aliases
            for token in tokens
            if len(alias) >= 5 and len(token) >= 5
        )

        if direct_match:

            findings.append((
                45,
                f"Possible impersonation of {name}"
            ))

        elif similar_match:

            findings.append((
                35,
                f"Possible look-alike domain for {name}"
            ))

    return findings
