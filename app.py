import re
import urllib.parse
from datetime import datetime
from PIL import Image
import streamlit as st

st.set_page_config(
    page_title="حمايتك | فحص الرسائل والصور المزيفة",
    layout="wide",
)

if "alerts_log" not in st.session_state:
    st.session_state["alerts_log"] = []

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap');

    html, body, [class*="css"], .stApp, [data-testid="stAppViewContainer"] {
        font-family: 'Cairo', sans-serif !important;
        direction: rtl !important;
        text-align: right !important;
        background: linear-gradient(180deg, #050b1c 0%, #091533 48%, #071129 100%) !important;
        color: #eaf0ff !important;
    }

    [data-testid="stHeader"] {
        background: rgba(5, 11, 28, 0.75) !important;
    }

    h1, h2, h3, h4, p, label, span, div, li {
        color: #eaf0ff;
    }

    .navy-banner {
        background: linear-gradient(135deg, #091638 0%, #122963 55%, #193882 100%);
        border: 1px solid rgba(112, 156, 255, 0.35);
        border-right: 6px solid #4c84ff;
        border-radius: 18px;
        padding: 24px 28px;
        margin-bottom: 18px;
        box-shadow: 0 12px 28px rgba(2, 6, 20, 0.55);
    }

    .navy-banner h1 {
        margin: 0 0 6px 0;
        font-size: 1.7rem;
        font-weight: 800;
        color: #ffffff !important;
    }

    .navy-banner p {
        margin: 0;
        color: #c2d2fc !important;
        font-size: 0.98rem;
    }

    .navy-danger {
        background: linear-gradient(135deg, #270e2b 0%, #14143b 100%);
        border: 1px solid rgba(255, 107, 139, 0.45);
        border-right: 6px solid #ff4d6d;
        border-radius: 15px;
        padding: 18px 22px;
        margin: 14px 0;
        box-shadow: 0 8px 22px rgba(4, 8, 24, 0.45);
    }

    .navy-danger h3, .navy-danger p, .navy-danger strong, .navy-danger div {
        color: #ffe6ec !important;
    }

    .navy-safe {
        background: linear-gradient(135deg, #0b2442 0%, #0d1c3d 100%);
        border: 1px solid rgba(77, 184, 255, 0.4);
        border-right: 6px solid #38bdf8;
        border-radius: 15px;
        padding: 18px 22px;
        margin: 14px 0;
        box-shadow: 0 8px 22px rgba(4, 8, 24, 0.4);
    }

    .navy-safe strong, .navy-safe p {
        color: #e0f4ff !important;
    }

    .navy-son-alert {
        background: linear-gradient(135deg, #132554 0%, #0d1a3b 100%);
        border: 1px solid rgba(130, 168, 255, 0.48);
        border-right: 6px solid #7aa2ff;
        border-radius: 15px;
        padding: 16px 20px;
        margin: 12px 0;
        box-shadow: 0 8px 20px rgba(3, 7, 22, 0.42);
    }

    .navy-son-alert strong, .navy-son-alert span {
        color: #edf2ff !important;
    }

    .sms-action-btn {
        display: inline-block;
        margin-top: 12px;
        padding: 9px 18px;
        background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
        color: #ffffff !important;
        text-decoration: none !important;
        border-radius: 10px;
        font-weight: 700;
        font-size: 0.92rem;
        border: 1px solid rgba(165, 198, 255, 0.5);
    }

    .sms-action-btn:hover {
        background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
    }

    .navy-badge {
        display: inline-block;
        background-color: rgba(255, 77, 109, 0.2);
        color: #ff9eb2 !important;
        border: 1px solid rgba(255, 107, 139, 0.48);
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.86rem;
        font-weight: 700;
        margin: 6px 0 2px 6px;
    }

    .log-item {
        background-color: rgba(11, 24, 56, 0.85);
        border: 1px solid rgba(112, 156, 255, 0.28);
        border-right: 4px solid #4c84ff;
        border-radius: 12px;
        padding: 12px 16px;
        margin-bottom: 10px;
    }

    .stTextInput input, .stTextArea textarea {
        background-color: #0b1736 !important;
        color: #f3f6ff !important;
        border: 1px solid rgba(114, 156, 255, 0.35) !important;
        border-radius: 12px !important;
    }

    .stTextInput input::placeholder, .stTextArea textarea::placeholder {
        color: #8ea5dc !important;
    }

    [data-testid="stExpander"] {
        background-color: rgba(11, 23, 54, 0.82) !important;
        border: 1px solid rgba(110, 152, 255, 0.28) !important;
        border-radius: 14px !important;
    }

    .stButton > button {
        background: linear-gradient(135deg, #1b49c8 0%, #132e7a 100%) !important;
        color: #ffffff !important;
        border: 1px solid rgba(145, 182, 255, 0.42) !important;
        border-radius: 12px !important;
        font-weight: 700 !important;
        padding: 0.55rem 1.3rem !important;
    }

    .stButton > button:hover {
        background: linear-gradient(135deg, #255be8 0%, #193b9c 100%) !important;
        border-color: #a3c6ff !important;
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }

    .stTabs [data-baseweb="tab"] {
        background-color: #0b1633 !important;
        color: #b7c8f5 !important;
        border-radius: 10px 10px 0 0 !important;
        border: 1px solid rgba(108, 150, 255, 0.24) !important;
        padding: 8px 18px !important;
        font-weight: 700 !important;
    }

    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #183475 0%, #10224f 100%) !important;
        color: #ffffff !important;
        border-bottom: 2px solid #5c90ff !important;
    }

    .team-credit {
        text-align: center;
        color: #a9bef0 !important;
        font-size: 0.95rem;
        margin-top: 28px;
        padding: 14px;
        border-top: 1px solid rgba(108, 150, 255, 0.22);
        background-color: rgba(10, 21, 50, 0.72);
        border-radius: 12px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def normalize_arabic(text: str) -> str:
    """يوحّد الحروف العربية الشائعة في الكتابة (أ/إ/آ -> ا، ة -> ه، ى -> ي)."""
    text = text.lower()
    text = re.sub(r"[إأآا]", "ا", text)
    text = re.sub(r"ة", "ه", text)
    text = re.sub(r"ى", "ي", text)
    return text


SENSITIVE_PATTERNS = {
    "رقم الهوية أو الإقامة": [
        r"هويه",
        r"الهويه",
        r"هويتك",
        r"الاقامه",
        r"اقامه",
        r"اقامتك",
        r"\bnational\s*id\b",
        r"\biqama\b",
    ],
    "بيانات البطاقة البنكية": [
        r"بطاقه",
        r"البطاقه",
        r"بطاقتك",
        r"بطاقه\s*البنك",
        r"بطاقه\s*الصراف",
        r"مدي",
        r"فيزا",
        r"ماستر",
        r"\bcvv\b|\bcvc\b",
        r"تاريخ\s*الانتهاء",
        r"\bcard\b",
    ],
    "بيانات الجواز": [
        r"جواز",
        r"الجواز",
        r"جواز\s*السفر",
        r"جوازك",
        r"\bpassport\b",
    ],
    "كلمات المرور / الباسوردات": [
        r"كلمه\s*(المرور|السر)",
        r"باسورد",
        r"باسوورد",
        r"رمز\s*(التحقق|الدخول|المرور)",
        r"رقم\s*سري",
        r"\bpassword\b|\bpasscode\b|\botp\b",
    ],
}


def analyze_message_risk(text: str) -> dict:
    """يحلل الرسالة ويكتشف طلب البيانات الحساسة ويرفع نسبة الانتحال إلى 85% كحد أدنى."""
    raw_text = (text or "").strip()
    if not raw_text:
        return {
            "score": 0,
            "is_alert": False,
            "categories": [],
            "warning": "",
        }

    norm_text = normalize_arabic(raw_text)
    detected = []

    for label, patterns in SENSITIVE_PATTERNS.items():
        if any(re.search(pat, norm_text, flags=re.IGNORECASE) for pat in patterns):
            detected.append(label)

    if detected:
        score = min(98, 85 + (len(detected) - 1) * 4)
        warning = (
            "تحذير أمني عاجل: هذه الرسالة تطلب بيانات حساسة؛ يُعد ذلك مؤشراً على محاولة انتحال بنسبة 85% فأعلى. "
            "يُحذر بشدة من تداول أو مشاركة رقم الهوية أو بيانات البطاقة أو الجواز أو الباسوردات مع أي جهة."
        )
        return {
            "score": score,
            "is_alert": True,
            "categories": detected,
            "warning": warning,
        }

    return {
        "score": 15,
        "is_alert": False,
        "categories": [],
        "warning": "لم يتم رصد طلب مباشر لرقم الهوية أو البطاقة أو الجواز أو الباسوردات في النص المدخل، ومع ذلك يُنصح بالتحقق من مصدر الرسالة.",
    }


def format_saudi_phone(phone: str) -> str:
    """ينسق رقم الجوال السعودي إلى الصيغة الدولية."""
    clean_phone = (phone or "").strip().replace(" ", "")
    if clean_phone.startswith("05") and len(clean_phone) == 10:
        return "+966" + clean_phone[1:]
    if clean_phone.startswith("5") and len(clean_phone) == 9:
        return "+966" + clean_phone
    return clean_phone


def build_sms_link(phone: str, message: str) -> str:
    """ينشئ رابط SMS مباشر يفتح تطبيق الرسائل على الجوال بنص التنبيه جاهزاً."""
    formatted_phone = format_saudi_phone(phone)
    encoded_body = urllib.parse.quote(message)
    return f"sms:{formatted_phone}?body={encoded_body}"


def notify_son(son_name: str, son_contact: str, analysis: dict, auto_send: bool) -> dict:
    """يجهز تنبيه الابن ويسجله في سجل البلاغات ويولّد رابط إرسال SMS مباشر."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    name = (son_name or "").strip() or "الابن"
    raw_contact = (son_contact or "").strip()
    formatted_contact = format_saudi_phone(raw_contact) or "غير محدد"
    cats = "، ".join(analysis.get("categories", []))

    msg = (
        f"تنبيه أمني من حمايتك إلى {name} ({formatted_contact}) بتاريخ {timestamp}: "
        f"تم رصد رسالة تطلب ({cats}) بنسبة انتحال {analysis['score']}% وتم تحذير المستخدم من تداول هذه البيانات."
    )

    if auto_send and raw_contact:
        status = "تم تجهيز البلاغ وتفعيل إشعار الابن"
    elif raw_contact:
        status = "تم تسجيل التنبيه للابن"
    else:
        status = "تم تسجيل التنبيه في السجل (أدخل رقم جوال الابن لتفعيل زر الرسالة المباشرة)"

    sms_url = build_sms_link(raw_contact, msg) if raw_contact else ""

    alert_entry = {
        "time": timestamp,
        "son": name,
        "phone": formatted_contact,
        "categories": cats,
        "score": analysis["score"],
        "message": msg,
    }
    st.session_state["alerts_log"].insert(0, alert_entry)

    return {
        "status": status,
        "message": msg,
        "sms_url": sms_url,
    }


def analyze_fake_image(img: Image.Image) -> dict:
    """فحص أولي لخصائص الصورة لتقدير احتمالية التلاعب أو التزييف."""
    width, height = img.size
    img_format = img.format or "غير معروف"
    exif_data = img.getexif()
    has_exif = bool(exif_data)

    reasons = []
    suspicion = 20

    if not has_exif:
        reasons.append("الصورة تفتقر إلى بيانات الكاميرا/الوصف (EXIF)، وهو أمر شائع في الصور المعاد حفظها أو المولدة.")
        suspicion += 25

    if width < 300 or height < 300:
        reasons.append("دقة الصورة منخفضة جداً، مما قد يُستخدم لإخفاء آثار التعديل أو التزييف.")
        suspicion += 15

    if img_format.upper() == "WEBP" and not has_exif:
        reasons.append("صيغة WEBP بدون بيانات وصفية تُستخدم بكثرة في الصور المنقولة أو المولدة رقمياً.")
        suspicion += 10

    suspicion = min(suspicion, 85)
    if not reasons:
        reasons.append("الخصائص الأساسية للصورة تبدو طبيعية مبدئياً، ويُفضل التحقق من المصدر إذا كانت مرتبطة برسالة مشبوهة.")

    return {
        "suspicion": suspicion,
        "width": width,
        "height": height,
        "format": img_format,
        "has_exif": has_exif,
        "reasons": reasons,
    }


st.markdown(
    """
    <div class="navy-banner">
        <h1>حمايتك | فحص الرسائل والصور المزيفة</h1>
        <p>نظام ذكي لكشف محاولات الانتحال وطلب البيانات الحساسة وفحص الصور المزيفة مع تنبيه فوري للابن</p>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.expander("أخبر ابني | إعدادات تنبيه الابن عند رصد محاولة انتحال", expanded=True):
    c1, c2, c3 = st.columns(3)
    with c1:
        son_name = st.text_input("اسم الابن", placeholder="مثال: عبدالله")
    with c2:
        son_contact = st.text_input("رقم جوال الابن", placeholder="05xxxxxxxx")
    with c3:
        auto_notify = st.checkbox("إبلاغ الابن تلقائياً عند الانتحال 85%+", value=True)

tab_msg, tab_img, tab_log = st.tabs(["فحص الرسائل", "فحص الصور المزيفة", "سجل بلاغات الابن"])

with tab_msg:
    msg_text = st.text_area(
        "أدخل نص الرسالة لفحصها",
        height=145,
        placeholder="اكتب أو الصق الرسالة هنا للتحقق من طلب رقم الهوية أو بيانات البطاقة أو الجواز أو الباسوردات...",
    )
    if st.button("فحص الرسالة", key="btn_check_msg"):
        res = analyze_message_risk(msg_text)
        if res["is_alert"]:
            badges = "".join(f'<span class="navy-badge">{c}</span>' for c in res["categories"])
            st.markdown(
                f"""
                <div class="navy-danger">
                    <h3>نسبة الانتحال: {res["score"]}%</h3>
                    <p>{res["warning"]}</p>
                    <div><strong>البيانات المطلوبة:</strong><br>{badges}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            son_res = notify_son(
                son_name=son_name,
                son_contact=son_contact,
                analysis=res,
                auto_send=auto_notify,
            )
            sms_button_html = ""
            if son_res["sms_url"]:
                sms_button_html = (
                    f'<br><a class="sms-action-btn" href="{son_res["sms_url"]}">'
                    f"فتح تطبيق الرسائل لإرسال التنبيه إلى {son_name.strip() or 'الابن'}</a>"
                )
            st.markdown(
                f"""
                <div class="navy-son-alert">
                    <strong>أخبر ابني — {son_res["status"]}:</strong><br>
                    <span>{son_res["message"]}</span>
                    {sms_button_html}
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f"""
                <div class="navy-safe">
                    <strong>نسبة الانتحال: {res["score"]}%</strong>
                    <p>{res["warning"]}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

with tab_img:
    uploaded_img = st.file_uploader(
        "ارفع الصورة المراد فحصها (JPG, PNG, WEBP)",
        type=["jpg", "jpeg", "png", "webp"],
    )
    if uploaded_img is not None:
        image = Image.open(uploaded_img)
        st.image(image, caption="الصورة المرفوعة", use_container_width=True)

        if st.button("فحص الصورة المزيفة", key="btn_check_img"):
            img_res = analyze_fake_image(image)
            box_class = "navy-danger" if img_res["suspicion"] >= 60 else "navy-safe"
            bullets = "".join(f"<li>{r}</li>" for r in img_res["reasons"])
            exif_label = "موجودة" if img_res["has_exif"] else "غير موجودة"
            st.markdown(
                f"""
                <div class="{box_class}">
                    <h3>مؤشر الاشتباه في التزييف/التعديل: {img_res["suspicion"]}%</h3>
                    <p>الأبعاد: {img_res["width"]}×{img_res["height"]} | الصيغة: {img_res["format"]} | البيانات الوصفية EXIF: {exif_label}</p>
                    <ul>{bullets}</ul>
                </div>
                """,
                unsafe_allow_html=True,
            )

with tab_log:
    logs = st.session_state["alerts_log"]
    if not logs:
        st.info("لا توجد بلاغات مسجلة حتى الآن. عند رصد أي رسالة تطلب بيانات حساسة ستظهر هنا تلقائياً.")
    else:
        if st.button("مسح السجل", key="btn_clear_log"):
            st.session_state["alerts_log"] = []
            st.rerun()
        for item in logs:
            st.markdown(
                f"""
                <div class="log-item">
                    <strong>الوقت:</strong> {item["time"]} | <strong>المستلم:</strong> {item["son"]} ({item["phone"]}) | <strong>نسبة الانتحال:</strong> {item["score"]}%<br>
                    <span>{item["message"]}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

st.markdown(
    '<div class="team-credit"><strong>تم تطوير الموقع عن طريق فريق سمو</strong></div>',
    unsafe_allow_html=True,
)
