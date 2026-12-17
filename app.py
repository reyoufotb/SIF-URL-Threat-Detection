
import json
import unicodedata
from html import escape
from urllib.parse import urlsplit

import streamlit as st
from hybrid_scanner import hybrid_scan


st.set_page_config(
    page_title="SIF | سيف",
    layout="wide",
    initial_sidebar_state="collapsed"
)


st.markdown("""
<style>

:root {
    --paper: #f6f7f3;
    --white: #ffffff;
    --green: #124b38;
    --ink: #172c23;
    --muted: #63736a;
    --line: #dfe5dc;
}

.stApp,
[data-testid="stAppViewContainer"] {
    background: var(--paper);
    color: var(--ink);
}

[data-testid="stHeader"] {
    background: transparent;
}

.stDeployButton {
    display: none;
}

.block-container {
    max-width: 1060px;
    padding: 2.5rem 2.25rem 3rem !important;
}

.stApp,
.stApp input,
.stApp button,
.stApp p,
.stApp h1,
.stApp h2,
.stApp h3 {
    font-family: "Segoe UI", Tahoma, Arial, sans-serif;
}

.sif-brand {
    display: flex;
    align-items: baseline;
    gap: 13px;
    direction: ltr;
}

.sif-brand strong {
    font-size: 2rem;
    color: var(--green);
    font-weight: 800;
    letter-spacing: .025em;
    line-height: 1;
}

.sif-brand span {
    font-size: 1.6rem;
    color: var(--green);
    font-weight: 700;
    padding-left: 13px;
    border-left: 1px solid #bccbc1;
}

.sif-tagline {
    font-size: .77rem;
    letter-spacing: .045em;
    color: var(--muted);
    margin-top: 9px;
    direction: ltr;
}

.st-key-sif_header [data-testid="stButton"] button {
    background: transparent !important;
    color: var(--green) !important;
    border: 1px solid var(--line) !important;
    border-radius: 8px;
}

.sif-intro {
    margin: 2.25rem 0 1.2rem;
}

.sif-intro h1 {
    margin: 0 0 9px;
    padding: 0;
    color: var(--ink);
    font-weight: 690;
    font-size: clamp(1.65rem, 3.5vw, 2.55rem);
    line-height: 1.3;
    letter-spacing: -.025em;
}

.sif-intro p {
    margin: 0;
    color: var(--muted);
    line-height: 1.65;
    font-size: 1rem;
}

[data-testid="stForm"] {
    background: var(--white);
    border: 1px solid var(--line);
    border-radius: 13px;
    padding: 1.05rem !important;
    box-shadow: 0 3px 12px #15392606;
}

.stTextInput input {
    direction: ltr;
    text-align: left;
    background: #ffffff;
    color: #172c23;
    font-size: 1rem;
    min-height: 48px;
}

.stTextInput [data-baseweb="input"] {
    border: 1px solid #cbd6cd;
    background: #ffffff;
    border-radius: 8px;
}

.stFormSubmitButton button {
    background: var(--green) !important;
    color: #ffffff !important;
    border: 1px solid var(--green) !important;
    min-height: 48px;
    width: 100%;
    border-radius: 8px;
    font-weight: 650;
}

.stFormSubmitButton button:hover {
    background: #216448 !important;
}

.stFormSubmitButton button:focus-visible {
    outline: 3px solid #a8c9b3;
    outline-offset: 3px;
}

.sif-hint {
    font-size: .85rem;
    color: var(--muted);
    margin: .1rem 0 1.65rem;
    line-height: 1.6;
}

.sif-label {
    font-size: .82rem;
    color: var(--muted);
    margin-bottom: 5px;
}

.sif-result {
    background: #ffffff;
    border: 1px solid var(--line);
    border-radius: 14px;
    padding: 1.4rem;
    box-shadow: 0 3px 12px #15392605;
}

.sif-result-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 16px;
    flex-wrap: wrap;
}

.sif-domain {
    font-size: clamp(1.1rem, 2.2vw, 1.45rem);
    font-weight: 650;
    color: var(--ink);
    overflow-wrap: anywhere;
    word-break: break-word;
}

.sif-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 9px 13px;
    border-radius: 999px;
    font-weight: 650;
    font-size: .88rem;
    max-width: 100%;
}

.sif-dot {
    width: 9px;
    height: 9px;
    background: currentColor;
    border-radius: 50%;
    flex: 0 0 9px;
}

.sif-scale {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 8px;
    margin: 1.5rem 0 .2rem;
}

.sif-segment {
    min-width: 0;
    font-size: .8rem;
    line-height: 1.4;
    color: var(--muted);
}

.sif-segment .bar {
    height: 7px;
    border-radius: 3px;
    margin-bottom: 9px;
    opacity: .72;
    background: var(--segment);
}

.sif-segment.active {
    font-weight: 750;
    color: var(--ink);
}

.sif-segment.active .bar {
    opacity: 1;
    height: 10px;
    outline: 2px solid #ffffff;
    box-shadow: 0 0 0 1px var(--segment);
}

.sif-scale-note {
    font-size: .78rem;
    color: var(--muted);
    margin: 10px 0 0;
    line-height: 1.6;
}

.sif-section {
    font-size: 1.09rem;
    font-weight: 680;
    color: var(--ink);
    margin: 1.4rem 0 .7rem;
}

.sif-engine-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 13px;
}

.sif-engine {
    background: #ffffff;
    border: 1px solid var(--line);
    border-radius: 12px;
    min-width: 0;
    padding: 1.1rem 1.15rem;
}

.sif-engine-name {
    font-size: .86rem;
    color: var(--muted);
    line-height: 1.45;
    margin-bottom: .55rem;
}

.sif-engine-value {
    font-size: clamp(1.25rem, 2.3vw, 1.85rem);
    color: var(--green);
    font-weight: 720;
    line-height: 1.2;
    overflow-wrap: anywhere;
}

.sif-engine-note {
    color: var(--muted);
    font-size: .78rem;
    line-height: 1.5;
    margin-top: 8px;
}

.sif-evidence-grid {
    display: grid;
    grid-template-columns: 1.15fr 1fr;
    gap: 13px;
    margin-top: 15px;
}

.sif-panel {
    background: #ffffff;
    border: 1px solid var(--line);
    border-radius: 12px;
    padding: 1.1rem 1.2rem;
    min-width: 0;
    overflow-wrap: anywhere;
}

.sif-panel h3 {
    font-size: .98rem;
    font-weight: 700;
    color: var(--ink);
    margin: 0 0 12px;
    padding: 0;
}

.sif-panel p,
.sif-panel li {
    font-size: .92rem;
    color: #3f5046;
    line-height: 1.8;
    margin: 0;
}

.sif-panel ul {
    padding-inline-start: 1.2rem;
    margin: 0;
}

.sif-panel li + li {
    margin-top: 7px;
}

.sif-note {
    color: var(--muted);
    font-size: .81rem;
    line-height: 1.7;
    margin: .65rem 0;
}

.sif-foot {
    border-top: 1px solid var(--line);
    margin-top: 2.1rem;
    padding-top: .8rem;
    font-size: .79rem;
    line-height: 1.6;
    color: var(--muted);
}

.stDownloadButton button {
    border-radius: 8px;
    border-color: #bfcfc1;
    color: var(--green);
}

@media (max-width: 800px) {

    .block-container {
        padding: 2rem 1.3rem 2rem !important;
    }

    .sif-engine-grid {
        gap: 8px;
    }

    .sif-engine {
        padding: .9rem;
    }

    .sif-intro {
        margin-top: 1.65rem;
    }

}

@media (max-width: 600px) {

    .block-container {
        padding: 1.3rem .9rem 2rem !important;
    }

    .sif-intro {
        margin-top: .85rem;
    }

    .sif-result {
        padding: 1rem;
    }

    .sif-engine-grid,
    .sif-evidence-grid {
        grid-template-columns: 1fr;
        gap: 9px;
    }

    .sif-engine {
        padding: .95rem 1rem;
    }

    .sif-engine-value {
        font-size: 1.55rem;
    }

    .sif-scale {
        gap: 6px;
        margin-top: 1rem;
    }

    .sif-segment {
        font-size: .76rem;
    }

    [data-testid="stForm"] [data-testid="stHorizontalBlock"] {
        flex-direction: column !important;
    }

    [data-testid="stForm"] [data-testid="stHorizontalBlock"] > div {
        width: 100% !important;
        flex: 1 1 auto !important;
        min-width: 0 !important;
    }

    .st-key-sif_header [data-testid="stHorizontalBlock"] {
        flex-wrap: wrap !important;
    }

    .st-key-sif_header [data-testid="stHorizontalBlock"] > [data-testid="stColumn"]:first-child {
        flex: 1 1 100% !important;
        width: 100% !important;
    }

    .st-key-sif_header [data-testid="stHorizontalBlock"] > [data-testid="stColumn"]:nth-child(2) {
        flex: 2 1 0 !important;
        min-width: 0 !important;
        width: auto !important;
    }

    .st-key-sif_header [data-testid="stHorizontalBlock"] > [data-testid="stColumn"]:nth-child(3) {
        flex: 1 1 0 !important;
        min-width: 0 !important;
        width: auto !important;
    }

    .sif-brand strong {
        font-size: 1.8rem;
    }

    .sif-brand span {
        font-size: 1.4rem;
    }

}

</style>
""", unsafe_allow_html=True)


if "sif_theme_dark" not in st.session_state:

    st.session_state["sif_theme_dark"] = False


def change_theme():

    st.session_state["sif_theme_dark"] = (
        not st.session_state["sif_theme_dark"]
    )


dark_mode = st.session_state["sif_theme_dark"]


if dark_mode:

    st.markdown("""
    <style>

    :root {
        --paper: #101914;
        --white: #192820;
        --green: #8ac7a5;
        --ink: #e9f1eb;
        --muted: #a5b5aa;
        --line: #30433a;
    }

    .stApp,
    [data-testid="stAppViewContainer"] {
        background: var(--paper) !important;
        color: var(--ink) !important;
    }

    .sif-result,
    .sif-engine,
    .sif-panel,
    [data-testid="stForm"] {
        background: var(--white) !important;
        border-color: var(--line) !important;
    }

    .sif-panel p,
    .sif-panel li {
        color: var(--ink) !important;
    }

    .sif-segment.active .bar {
        outline-color: var(--white);
    }

    .stTextInput input,
    .stTextInput [data-baseweb="input"] {
        background: var(--paper) !important;
        color: var(--ink) !important;
        border-color: var(--line) !important;
    }

    .stFormSubmitButton button {
        background: #28634b !important;
        color: #ffffff !important;
        border-color: #28634b !important;
    }

    .stDownloadButton button,
    [data-testid="stExpander"] {
        background: var(--white) !important;
        color: var(--green) !important;
        border-color: var(--line) !important;
    }

    [data-testid="stExpander"] summary {
        color: var(--ink) !important;
    }

    .st-key-sif_header [data-testid="stSegmentedControl"] button {
        background: var(--white) !important;
        color: var(--ink) !important;
        border-color: var(--line) !important;
    }

    </style>
    """, unsafe_allow_html=True)


with st.container(key="sif_header"):

    left, right, mode = st.columns(
        [4, 3, 1.5],
        vertical_alignment="center"
    )

    with left:

        st.markdown(

            '<div>'

            '<div class="sif-brand">'

            '<strong>SIF</strong>'

            '<span>سيف</span>'

            '</div>'

            '<div class="sif-tagline">'

            'Scan · Identify · Flag'

            '</div>'

            '</div>',

            unsafe_allow_html=True

        )

    with right:

        language = st.segmented_control(

            "Language / اللغة",

            ["العربية", "English"],

            default="العربية",

            label_visibility="collapsed",

            key="sif_lang_v2"

        )

    ar = language != "English"

    direction = "rtl" if ar else "ltr"

    with mode:

        label = (
            ("فاتح" if ar else "Light")
            if dark_mode
            else ("داكن" if ar else "Dark")
        )

        st.button(

            label,

            icon=(
                ":material/light_mode:"
                if dark_mode
                else ":material/dark_mode:"
            ),

            help=(
                "تغيير مظهر الموقع"
                if ar
                else "Change appearance"
            ),

            on_click=change_theme,

            key="sif_theme_button"

        )


def t(en, arabic):

    return arabic if ar else en


def h(value):

    return escape(str(value), quote=True)


def view(markup):

    st.markdown(
        markup,
        unsafe_allow_html=True
    )


def note(message):

    view(
        f'<p class="sif-note" dir="{direction}">'
        f'{h(message)}</p>'
    )


def validate_url(value):

    url = value.strip()

    if (

        not url

        or len(url) > 4096

        or "\\" in url

        or any(
            c.isspace()
            or unicodedata.category(c) == "Cc"
            for c in url
        )

    ):

        raise ValueError("Invalid URL")

    parsed = urlsplit(url)

    if (

        parsed.scheme.lower() not in ("http", "https")

        or not parsed.hostname

    ):

        raise ValueError("Invalid URL")

    _ = parsed.port

    return url


def translate_indicator(value):

    if not ar:

        return value

    known = {

        "Unencrypted HTTP connection":
            "اتصال HTTP غير مشفر",

        "Potentially misleading URL structure":
            "بنية الرابط قد تكون مضللة",

        "IP address used instead of domain name":
            "عنوان IP بدل اسم النطاق",

        "Account-related keywords detected":
            "كلمات مرتبطة بالحسابات أو الدفع",

        "Punycode domain detected":
            "نطاق بصيغة Punycode",

        "Unicode characters detected in domain":
            "أحرف Unicode في اسم النطاق",

        "Redirect parameters detected":
            "معاملات لإعادة التوجيه",

        "Unusually long URL":
            "طول الرابط غير معتاد"

    }

    brands = {

        "Al Rajhi Bank": "مصرف الراجحي",

        "Absher": "أبشر",

        "Najiz": "ناجز",

        "Saudi Post SPL": "سبل"

    }

    prefixes = (

        "Possible impersonation of ",

        "Possible look-alike domain for "

    )

    for prefix in prefixes:

        if value.startswith(prefix):

            brand = value[len(prefix):]

            return (

                "انتحال محتمل لجهة: "

                + brands.get(brand, brand)

            )

    return known.get(value, value)


def display_assessment(result):

    ml_ok = result.get("ml_score") is not None

    ti_ok = result.get("ti_status") in (

        "Listed",

        "Not Listed"

    )

    risk = result.get("final_risk")

    if (

        risk not in ("High", "Medium", "Low")

        or (

            risk == "Low"

            and not (ml_ok and ti_ok)

        )

    ):

        risk = "Uncertain"

    return risk, ml_ok and ti_ok


title = t(

    "Check before you click.",

    "تحقّق قبل ما تفتح."

)

description = t(

    "Assess a link for signs of phishing and impersonation.",

    "افحص الروابط واكتشف مؤشرات التصيد وانتحال الجهات."

)


view(

    f'<div class="sif-intro" dir="{direction}">'

    f'<h1>{h(title)}</h1>'

    f'<p>{h(description)}</p>'

    '</div>'

)


with st.form("sif_url_form_v2"):

    input_col, button_col = st.columns(

        [4, 1],

        vertical_alignment="center"

    )

    with input_col:

        entered = st.text_input(

            t("Link", "الرابط"),

            placeholder="https://example.com",

            label_visibility="collapsed",

            key="sif_input_v2"

        )

    with button_col:

        submit = st.form_submit_button(

            t("Check link", "فحص الرابط"),

            type="primary"

        )


hint = t(

    "Passive analysis. The destination is not opened.",

    "فحص دون فتح الرابط أو زيارة الموقع المستهدف."

)


view(

    f'<p class="sif-hint" dir="{direction}">'

    f'{h(hint)}</p>'

)


if submit:

    st.session_state.pop(

        "sif_result_v2",

        None

    )

    try:

        url = validate_url(entered)

        with st.spinner(

            t("Checking...", "جاري الفحص...")

        ):

            st.session_state["sif_result_v2"] = (

                hybrid_scan(url)

            )

    except ValueError:

        st.warning(t(

            "Enter a valid HTTP or HTTPS link.",

            "أدخل رابطًا صالحًا يبدأ بـ HTTP أو HTTPS."

        ))

    except Exception:

        st.error(t(

            "Unable to complete the scan. Try again.",

            "تعذّر إكمال الفحص. حاول مرة أخرى."

        ))


if "sif_result_v2" in st.session_state:

    result = st.session_state["sif_result_v2"]

    risk, complete = display_assessment(result)


    labels = {

        "Low": t(

            "Low risk — not verified",

            "خطورة منخفضة — غير مؤكدة"

        ),

        "Medium": t(

            "Medium risk",

            "خطورة متوسطة"

        ),

        "High": t(

            "High risk",

            "خطورة عالية"

        ),

        "Uncertain": t(

            "Incomplete assessment",

            "تقييم غير مكتمل"

        )

    }


    colors = {

        "Low": (

            "#237044",

            "#e8f3eb",

            "#38945e"

        ),

        "Medium": (

            "#835907",

            "#fff2d7",

            "#d69b29"

        ),

        "High": (

            "#a22d39",

            "#fce9eb",

            "#d34f55"

        ),

        "Uncertain": (

            "#58635c",

            "#eef0ec",

            "#A4ADA5"

        )

    }


    fg, bg, _ = colors[risk]

    scale = ""

    risk_levels = (

        ("Low", t("Low", "منخفضة")),

        ("Medium", t("Medium", "متوسطة")),

        ("High", t("High", "عالية"))

    )


    for level, label in risk_levels:

        active = (

            " active" if risk == level else ""

        )

        selected = (

            ' aria-current="true"' if active else ""

        )

        scale += (

            f'<div class="sif-segment{active}"'

            f'{selected} '

            f'style="--segment:{colors[level][2]}">'

            f'<div class="bar"></div>'

            f'{h(label)}</div>'

        )


    view(

        f'<section class="sif-result" dir="{direction}">'

        f'<div class="sif-result-top">'

        f'<div>'

        f'<div class="sif-label">'

        f'{h(t("Last checked domain", "آخر نطاق تم فحصه"))}'

        f'</div>'

        f'<div class="sif-domain">'

        f'<bdi dir="ltr">'

        f'{h(result.get("domain", "—"))}'

        f'</bdi></div>'

        f'</div>'

        f'<span class="sif-badge" '

        f'style="background:{bg};color:{fg}">'

        f'<span class="sif-dot"></span>'

        f'{h(labels[risk])}</span>'

        f'</div>'

        f'<div class="sif-scale">'

        f'{scale}</div>'

        f'<p class="sif-scale-note">'

        f'{h(t("A low-risk assessment is not a guarantee of safety.", "انخفاض الخطورة لا يعني أن الرابط آمن بشكل مؤكد."))}'

        f'</p>'

        f'</section>'

    )


    if not complete:

        st.warning(t(

            "Some detection engines are unavailable. "
            "The assessment may be incomplete.",

            "بعض محركات الكشف غير متاحة، "
            "وقد يكون التقييم غير مكتمل."

        ))


    def engine(name, value, description):

        return (

            f'<article class="sif-engine">'

            f'<div class="sif-engine-name">'

            f'{h(name)}</div>'

            f'<div class="sif-engine-value">'

            f'{h(value)}</div>'

            f'<div class="sif-engine-note">'

            f'{h(description)}</div>'

            f'</article>'

        )


    rule = result.get("heuristic_score")

    ml = result.get("ml_score")

    ti = result.get("ti_status")


    ti_labels = {

        "Listed":
            t("Listed", "مدرج"),

        "Not Listed":
            t("Not listed", "غير مدرج"),

        "Unavailable":
            t("Unavailable", "غير متاح")

    }


    cards = "".join((

        engine(

            t("Link structure", "بنية الرابط"),

            f"{rule}/100"

            if rule is not None else "—",

            t(

                "Structural risk score",

                "درجة الخطورة الهيكلية"

            )

        ),

        engine(

            t("Machine learning", "تعلم الآلة"),

            f"{ml:.1f}%"

            if ml is not None else "—",

            t(

                "Estimated suspicion score",

                "درجة الاشتباه المقدّرة"

            )

        ),

        engine(

            t(

                "Threat intelligence",

                "استخبارات التهديدات"

            ),

            ti_labels.get(

                ti,

                t("Unknown", "غير معروف")

            ),

            t(

                "Local feed match",

                "المطابقة مع قاعدة محلية"

            )

        )

    ))


    view(

        f'<h2 class="sif-section" dir="{direction}">'

        f'{h(t("Detection results", "نتائج الفحص"))}'

        f'</h2>'

        f'<div class="sif-engine-grid" dir="{direction}">'

        f'{cards}</div>'

    )


    note(t(

        "Model scores are estimates. "
        "A link absent from the threat feed may still be harmful.",

        "درجة النموذج تقديرية، وقد تكون الروابط "
        "غير المدرجة في قاعدة التهديدات ضارة."

    ))


    indicators = result.get("indicators") or []


    if indicators:

        evidence = (

            '<ul>'

            + ''.join(

                f'<li>{h(translate_indicator(str(item)))}</li>'

                for item in indicators

            )

            + '</ul>'

        )

    else:

        evidence = (

            f'<p>'

            f'{h(t("No obvious structural indicators detected.", "لم تُرصد مؤشرات هيكلية واضحة."))}'

            f'</p>'

        )


    actions = {

        "High": t(

            "Avoid opening the link. "
            "Verify its source through a trusted channel.",

            "لا تفتح الرابط. "
            "تحقّق من مصدره عبر قناة موثوقة."

        ),

        "Medium": t(

            "Verify the sender and domain before proceeding.",

            "تحقّق من المرسل والنطاق قبل المتابعة."

        ),

        "Low": t(

            "The link has not been independently verified. "
            "Confirm the source before sharing information.",

            "لم يتم التحقق من سلامة الرابط نهائيًا. "
            "تأكد من المصدر قبل مشاركة المعلومات."

        ),

        "Uncertain": t(

            "Try again or verify the source independently. "
            "Do not rely on this result alone.",

            "أعد الفحص أو تحقّق من المصدر بشكل مستقل. "
            "لا تعتمد على هذه النتيجة وحدها."

        )

    }


    view(

        f'<div class="sif-evidence-grid" dir="{direction}">'

        f'<article class="sif-panel">'

        f'<h3>'

        f'{h(t("Suspicious indicators", "مؤشرات الاشتباه"))}'

        f'</h3>'

        f'{evidence}'

        f'</article>'

        f'<article class="sif-panel">'

        f'<h3>'

        f'{h(t("Recommended action", "الإجراء المقترح"))}'

        f'</h3>'

        f'<p>{h(actions[risk])}</p>'

        f'</article>'

        f'</div>'

    )


    with st.expander(t(

        "Threat feed details",

        "تفاصيل قاعدة التهديدات"

    )):

        st.text(

            f'Source: {result.get("ti_source", "—")}'

        )

        st.text(

            f'Last download (UTC): '

            f'{result.get("ti_last_download") or "—"}'

        )

        note(t(

            "The feed may not include all recent threats.",

            "قد لا تشمل القاعدة جميع التهديدات الحديثة."

        ))


    fields = (

        "domain",
        "final_risk",
        "heuristic_score",
        "heuristic_risk",
        "indicators",
        "ml_prediction",
        "ml_score",
        "ti_source",
        "ti_status",
        "ti_last_download"

    )


    report = {

        key: result.get(key)

        for key in fields

    }


    report["displayed_risk"] = risk


    st.download_button(

        t("Download report", "تحميل التقرير"),

        data=json.dumps(

            report,

            ensure_ascii=False,

            indent=2

        ),

        file_name="sif_report.json",

        mime="application/json"

    )


footer = t(

    "SIF · Passive link risk assessment.",

    "سيف (SIF) — أداة لتقييم مخاطر الروابط دون فتحها."

)


view(

    f'<footer class="sif-foot" dir="{direction}">'

    f'{h(footer)}</footer>'

)
