import  streamlit as st
from PIL import Image

st.set_page_config(
    page_title="حمايتك | فحص الرسائل والصور المزيفة",
    page_icon="🛡️",
    layout="wide",
)

st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap');

        html, body, [class*="css"] {
            font-family: 'IBM Plex Sans Arabic', sans-serif;
            direction: RTL;
            text-align: right;
        }

        .stApp {
            background-color: #F7F3EB;
            color: #1E293B;
        }

        .block-container {
            padding-top: 1.8rem;
            padding-bottom: 2.5rem;
            max-width: 1120px;
        }

        .hero-box {
            background: linear-gradient(135deg, #0B3C5D 0%, #145374 100%);
            color: #FFFFFF;
            border-radius: 20px;
            padding: 28px 32px;
            margin-bottom: 22px;
            text-align: right;
            box-shadow: 0 10px 25px rgba(11, 60, 93, 0.10);
        }

        .hero-box h1 {
            color: #FFFFFF;
            font-size: 27px;
            font-weight: 700;
            margin: 0 0 8px 0;
            text-align: right;
        }

        .hero-box p {
            color: #E2E8F0;
            font-size: 15px;
            margin: 0;
            text-align: right;
            line-height: 1.7;
        }

        .right-heading {
            text-align: right;
            font-size: 20px;
            font-weight: 700;
            color: #0F172A;
            margin: 14px 0 10px 0;
        }

        .stTextArea textarea {
            background-color: #FFFDF9 !important;
            border: 1px solid #DDD3BE !important;
            border-radius: 12px !important;
            font-size: 15px !important;
            color: #1E293B !important;
        }

        .result-box {
            background-color: #FFFDF9;
            border: 1px solid #E6DEC8;
            border-right: 5px solid #0B3C5D;
            border-radius: 16px;
            padding: 20px 24px;
            margin-top: 16px;
            text-align: right;
            box-shadow: 0 6px 18px rgba(15, 23, 42, 0.04);
        }

        .result-box h4 {
            margin: 0 0 10px 0;
            font-size: 18px;
            font-weight: 700;
            color: #0B3C5D;
        }

        .result-box strong {
            font-weight: 700;
            color: #0F172A;
        }

        .stButton > button {
            background-color: #0B3C5D;
            color: #FFFFFF;
            border: none;
            border-radius: 12px;
            padding: 11px 20px;
            font-size: 15px;
            font-weight: 600;
            width: 100%;
            display: flex;
            justify-content: center;
            align-items: center;
            text-align: center;
            transition: all 0.2s ease;
        }

        .stButton > button:hover {
            background-color: #092E47;
            color: #FFFFFF;
        }

        .team-credit {
            text-align: center;
            font-size: 14px;
            font-weight: 700;
            color: #475569;
            margin-top: 34px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

SAMPLE_MESSAGES = {
    "اختر مثالاً جاهزاً...": "",
    "رسالة بنك مزيفة": "عاجل: تم إيقاف بطاقتك البنكية مؤقتاً. حدث بياناتك فوراً عبر الرابط: http://bit-secure-update.xyz لتجنب إغلاق الحساب.",
    "شحنة مشبوهة": "شركة الشحن: طردك بانتظار سداد رسوم جمركية 9 ريال خلال ساعتين وإلا سيتم إرجاعه. ادخل هنا: http://track-parcel-fee.info",
    "رسالة عادية": "يعطيك العافية، مررت على السوق اليوم والأسعار مناسبة، إذا احتجت شيء خبرني قبل المغرب.",
}


def analyze_message(text: str) -> dict:
    clean = text.strip()
    score = 12
    reasons = []

    if any(k in clean for k in ["رابط", "http://", "https://"]):
        score += 36
        reasons.append("وجود رابط خارجي قد يقود إلى صفحة انتحال أو سرقة بيانات.")
    if any(k in clean for k in ["عاجل", "فوراً", "خلال ساعتين", "إيقاف"]):
        score += 30
        reasons.append("استخدام أسلوب الاستعجال والضغط الزمني لدفع المستهلك لتصرف سريع.")
    if any(k in clean for k in ["بطاقتك", "رسوم", "تحديث بيانات", "رقم سري"]):
        score += 20
        reasons.append("طلب تفاعل مالي أو بيانات حساسة عبر رسالة نصية.")

    score = min(score, 96)

    if score >= 70:
        level = "احتمال نصب مرتفع"
        advice = "لا تضغط على أي رابط، ولا تشارك أي بيانات مالية أو رموز تحقق، وتواصل مع الجهة عبر قناتها الرسمية."
    elif score >= 40:
        level = "رسالة مشبوهة — يلزم التحقق"
        advice = "تحقق من صحة الرسالة من مصدر مستقل قبل دفع أي رسوم أو إدخال بيانات."
    else:
        level = "تبدو طبيعية ومطمئنة"
        advice = "لا تظهر مؤشرات احتيال بارزة، ومع ذلك احرص دائماً على حماية بياناتك الشخصية."

    if not reasons:
        reasons.append("لا توجد روابط مشبوهة أو عبارات استعجال واحتيال شائعة في النص.")

    return {"score": score, "level": level, "reasons": reasons, "advice": advice}


def analyze_image(img: Image.Image) -> dict:
    width, height = img.size
    reasons = [
        f"أبعاد الصورة {width}×{height} بكسل؛ يُنصح بفحص الإضاءة والظلال والتفاصيل الدقيقة داخل الصورة.",
        "تحقق من تناسق الظلال، ودقة الخطوط الصغيرة، وعدم وجود تشوهات أو مبالغة بصرية مضللة للمستهلك.",
    ]
    return {
        "score": 45,
        "level": "تقييم مبدئي — يحتاج تحقق بصري أو ربط نموذج AI",
        "reasons": reasons,
        "advice": "قارن صورة المنتج بصور حقيقية ومراجعات موثوقة قبل الشراء.",
    }


if "msg_input" not in st.session_state:
    st.session_state.msg_input = ""

st.markdown(
    """
    <div class="hero-box">
        <h1>حمايتك — تحقق من الرسائل والصور قبل أن تقع في الخداع</h1>
        <p>أداة تساعد المستهلك على فحص الرسائل المشبوهة والتنبه للصور المزيفة أو المولّدة بالذكاء الاصطناعي.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

tab1, tab2 = st.tabs(["فحص رسالة نصية", "فحص صورة مزيفة بالـ AI"])

with tab1:
    st.markdown('<div class="right-heading">أدخل نص الرسالة للتحقق</div>', unsafe_allow_html=True)

    col_s1, col_s2 = st.columns([3.5, 1])
    with col_s1:
        selected_sample = st.selectbox(
            "أمثلة جاهزة:",
            list(SAMPLE_MESSAGES.keys()),
            label_visibility="collapsed",
        )
    with col_s2:
        if st.button("تعبئة المثال") and selected_sample != "اختر مثالاً جاهزاً...":
            st.session_state.msg_input = SAMPLE_MESSAGES[selected_sample]
            st.rerun()

    st.markdown('<div class="right-heading">نص الرسالة:</div>', unsafe_allow_html=True)
    user_msg = st.text_area(
        "نص الرسالة:",
        key="msg_input",
        height=135,
        placeholder="الصق هنا نص الرسالة التي وصلتك...",
        label_visibility="collapsed",
    )

    _, col_btn, _ = st.columns([1.2, 1.8, 1.2])
    with col_btn:
        check_msg = st.button("فحص الرسالة الآن", key="btn_msg")

    if check_msg:
        if not user_msg.strip():
            st.warning("الرجاء إدخال نص رسالة أولاً.")
        else:
            res = analyze_message(user_msg)
            st.progress(res["score"] / 100)
            st.markdown(
                f"""
                <div class="result-box">
                    <h4>النتيجة: {res['level']} ({res['score']}%)</h4>
                    <p><strong>الأسباب:</strong></p>
                    <ul>{''.join([f'<li>{r}</li>' for r in res['reasons']])}</ul>
                    <p><strong>النصيحة:</strong> {res['advice']}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

with tab2:
    st.markdown(
        '<div class="right-heading">ارفع صورة لفحص احتمالية التزييف بالذكاء الاصطناعي</div>',
        unsafe_allow_html=True,
    )

    uploaded_file = st.file_uploader(
        "اختر صورة للفحص (JPG, PNG, WEBP):",
        type=["jpg", "jpeg", "png", "webp"],
        key="img_uploader",
    )

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        col_img, col_info = st.columns([1, 1.3])

        with col_img:
            st.image(image, caption="الصورة المرفوعة", use_container_width=True)

        with col_info:
            if st.button("فحص الصورة الآن", key="btn_img"):
                img_res = analyze_image(image)
                st.progress(img_res["score"] / 100)
                st.markdown(
                    f"""
                    <div class="result-box">
                        <h4>التقييم: {img_res['level']} ({img_res['score']}%)</h4>
                        <p><strong>نقاط الفحص:</strong></p>
                        <ul>{''.join([f'<li>{r}</li>' for r in img_res['reasons']])}</ul>
                        <p><strong>النصيحة:</strong> {img_res['advice']}</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

st.markdown(
    '<div class="team-credit"><strong>تم تطوير الموقع عن طريق فريق سمو</strong></div>',
    unsafe_allow_html=True,
)
