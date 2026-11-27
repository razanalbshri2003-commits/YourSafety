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
        @import url('https://fonts.googleapis.com/css2?family=Almarai:wght@400;700;800&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap');

        html, body, [class*="css"] {
            font-family: 'Almarai', 'IBM Plex Sans Arabic', sans-serif;
            direction: RTL;
            text-align: right;
        }

        /* خلفية التطبيق الكحلية-البترولية الداكنة */
        .stApp {
            background: radial-gradient(circle at 80% 15%, #164963 0%, #0B253A 48%, #071726 100%);
            color: #E6F1F5;
        }

        .block-container {
            padding-top: 1.8rem;
            padding-bottom: 2.5rem;
            max-width: 1120px;
        }

        /* النصوص الكبيرة والعناوين */
        h1, h2, h3, .hero-box h1, .right-heading {
            font-family: 'Almarai', 'IBM Plex Sans Arabic', sans-serif;
            font-weight: 800 !important;
            color: #EAF6FA !important;
            letter-spacing: -0.2px;
        }

        .right-heading {
            text-align: right;
            font-size: 23px !important;
            margin: 16px 0 12px 0;
        }

        /* النصوص الصغيرة والوصفية */
        p, li, span, label, .stMarkdown p, .stMarkdown li {
            font-family: 'IBM Plex Sans Arabic', 'Almarai', sans-serif;
            font-size: 14.5px;
            font-weight: 400;
            line-height: 1.75;
            color: #CFE2EA;
        }

        /* البوكس العلوي بنفس هوية الكارت والحدود */
        .hero-box {
            background: linear-gradient(145deg, rgba(43, 84, 102, 0.78) 0%, rgba(25, 58, 75, 0.86) 100%);
            border: 1.5px solid rgba(114, 198, 214, 0.45);
            border-radius: 26px;
            padding: 28px 32px;
            margin-bottom: 22px;
            text-align: right;
            box-shadow: 0 12px 28px rgba(3, 12, 22, 0.35);
        }

        .hero-box h1 {
            font-size: 30px !important;
            margin: 0 0 10px 0;
            text-align: right;
        }

        .hero-box p {
            font-size: 15px;
            margin: 0;
            text-align: right;
            color: #DCECF2;
        }

        /* تنسيق التبويبات */
        .stTabs [data-baseweb="tab-list"] {
            gap: 10px;
            background-color: rgba(16, 41, 61, 0.7);
            padding: 8px;
            border-radius: 16px;
            border: 1px solid rgba(114, 198, 214, 0.25);
        }

        .stTabs [data-baseweb="tab"] {
            border-radius: 12px;
            color: #B9D4DF;
            font-weight: 700;
            font-size: 15px;
            padding: 8px 18px;
        }

        .stTabs [aria-selected="true"] {
            background-color: rgba(52, 104, 124, 0.85) !important;
            color: #FFFFFF !important;
            border: 1px solid rgba(125, 211, 227, 0.55) !important;
        }

        /* صندوق إدخال النص بنفس لون وحدود البوكس في التصميم */
        /* صندوق إدخال النص أبيض بحدود واضحة وكتابة غامقة */
        .stTextArea textarea {
            background-color: #FFFFFF !important;
            border: 1.5px solid rgba(114, 198, 214, 0.75) !important;
            border-radius: 20px !important;
            font-family: 'IBM Plex Sans Arabic', sans-serif !important;
            font-size: 14.5px !important;
            color: #0B253A !important;
            padding: 14px 16px !important;
        }

        .stTextArea textarea::placeholder {
            color: #64748B !important;
            font-size: 14px !important;
        }

        .stTextArea textarea:focus {
            border-color: #2D6880 !important;
            box-shadow: 0 0 0 2px rgba(103, 203, 224, 0.35) !important;
        }
        /* قائمة الأمثلة الجاهزة */
        div[data-baseweb="select"] > div {
            background-color: rgba(45, 86, 104, 0.65) !important;
            border: 1.5px solid rgba(114, 198, 214, 0.45) !important;
            border-radius: 14px !important;
            color: #EFF8FB !important;
            font-size: 14.5px !important;
        }

        /* رفع الصور */
        [data-testid="stFileUploaderDropzone"] {
            background-color: rgba(45, 86, 104, 0.55) !important;
            border: 1.5px dashed rgba(121, 212, 230, 0.55) !important;
            border-radius: 20px !important;
        }

        /* بوكس النتيجة بحدود كاملة واضحة */
        .result-box {
            background: linear-gradient(145deg, rgba(45, 86, 104, 0.72) 0%, rgba(27, 61, 78, 0.84) 100%);
            border: 1.5px solid rgba(121, 212, 230, 0.5);
            border-right: 6px solid #67CBE0;
            border-radius: 22px;
            padding: 22px 26px;
            margin-top: 16px;
            text-align: right;
            box-shadow: 0 10px 24px rgba(3, 12, 22, 0.28);
        }

        .result-box h4 {
            font-family: 'Almarai', 'IBM Plex Sans Arabic', sans-serif;
            margin: 0 0 12px 0;
            font-size: 21px;
            font-weight: 800;
            color: #EAF7FB;
        }

        .result-box p, .result-box li {
            font-size: 14.5px;
            color: #DCECF2;
        }

        .result-box strong {
            font-weight: 700;
            color: #9EE3F0;
        }

        /* الأزرار */
        .stButton > button {
            background: linear-gradient(135deg, #2D6880 0%, #1F4E63 100%);
            color: #FFFFFF;
            border: 1.5px solid rgba(121, 212, 230, 0.55);
            border-radius: 14px;
            padding: 11px 20px;
            font-family: 'Almarai', 'IBM Plex Sans Arabic', sans-serif;
            font-size: 15px;
            font-weight: 700;
            width: 100%;
            display: flex;
            justify-content: center;
            align-items: center;
            text-align: center;
            transition: all 0.2s ease;
        }

        .stButton > button:hover {
            background: linear-gradient(135deg, #387C98 0%, #265D75 100%);
            border-color: #9EE3F0;
            color: #FFFFFF;
        }

        .team-credit {
            text-align: center;
            font-size: 14.5px;
            font-weight: 700;
            color: #B7D3DE;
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
