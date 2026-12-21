import streamlit as st
from openai import OpenAI
from datetime import datetime

st.set_page_config(page_title="منيو المقصف", page_icon="🍴", layout="centered")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #fff5e6 0%, #ffe0b2 50%, #ffcc80 100%);
}
</style>
""", unsafe_allow_html=True)

MENU = {
    "🍳 البيض والفطائر": [
        ("بيض عادي", 2), ("بيض جبن", 3), ("مسحب", 3),
        ("فطيرة بيض سادة", 4), ("فطيرة بيض جبن", 5),
        ("فطيرة بيض جبنتين", 6), ("فطيرة جبن سادة", 4), ("فطيرة نوتيلا", 5),
    ],
    "🥪 الساندويتشات": [
        ("جبن سادة", 2), ("ساندويتش نوتيلا", 3), ("كرواسون جبن", 2),
    ],
    "🍟 البطاطس": [
        ("بطاطس صغير", 3), ("بطاطس كبير", 5),
    ],
    "☕ المشروبات": [
        ("عصيرات القبطان", 2), ("شاهي كرك", 2), ("شاهي عدني", 2),
        ("شاهي سادة", 2), ("نسكافه سادة", 2), ("نسكافه حليب", 3), ("ماء", 1),
    ],
    "🍫 البسكويتات": [
        ("جلاكسي", 2), ("كتكات", 2), ("بسكوت نجمة", 2), ("بقية البسكويتات", 1),
    ],
}

MENU_TEXT = "\n".join(f"{cat}: " + ", ".join(f"{n} ({p} ريال)" for n, p in items) for cat, items in MENU.items())

if "cart" not in st.session_state:
    st.session_state.cart = {}
if "view" not in st.session_state:
    st.session_state.view = "الرئيسية"
if "msgs" not in st.session_state:
    st.session_state.msgs = []
if "orders" not in st.session_state:
    st.session_state.orders = []

st.title("🍴 منيو المقصف")
st.warning("لا تغلق الصفحة عشان تحفظ طلباتك")
st.info("الدفع والاستلام في المقصف | أنت مسؤول عن طلبك")

if st.session_state.view == "الرئيسية":
    st.subheader("اختر القسم")
    for cat in MENU.keys():
        if st.button(cat, use_container_width=True):
            st.session_state.view = cat
            st.rerun()
else:
    if st.button("← رجوع", use_container_width=True):
        st.session_state.view = "الرئيسية"
        st.rerun()

    cat = st.session_state.view
    st.subheader(cat)
    if "بطاطس" in cat:
        st.error("في الصرف فقط — لا يمكنك الطلب الآن")
    elif "بسكويت" in cat:
        st.error("اشتريها فوراً عند المقصف")

    can_order = "بطاطس" not in cat and "بسكويت" not in cat
    for name, price in MENU[cat]:
        c1, c2, c3 = st.columns([3, 1, 1])
        c1.write(f"**{name}**")
        c2.write(f"{price} ريال")
        if can_order and c3.button("أضف", key="a"+name):
            st.session_state.cart[name] = st.session_state.cart.get(name, 0) + 1
            st.rerun()

st.divider()
st.subheader("🛒 السلة")
if st.session_state.cart:
    total = 0
    for name, qty in st.session_state.cart.items():
        price = next((p for items in MENU.values() for n, p in items if n == name), 0)
        total += price * qty
        st.write(f"{name} × {qty} = {price*qty} ريال")
    st.success(f"المجموع: {total} ريال")
    if st.button("اطلب الآن", type="primary"):
        st.session_state.orders.append({"total": total, "time": datetime.now().strftime("%H:%M")})
        st.success("تم الطلب!")
        st.session_state.cart = {}
        st.rerun()
else:
    st.info("السلة فارغة")

# المساعد الذكي
st.divider()
st.subheader("💬 المساعد الذكي")

history = ""
if st.session_state.orders:
    history = "طلبات سابقة: " + ", ".join(str(o["total"]) + " ريال" for o in st.session_state.orders[-3:])

SYSTEM = f"""أنت مساعد مقصف مدرسة. المنيو: {MENU_TEXT}
{history}
إذا صرف الطالب كثير نصحه يخفف. جاوب باختصار."""

for m in st.session_state.msgs:
    with st.chat_message(m["role"]):
        st.write(m["content"])

if q := st.chat_input("اسأل المساعد..."):
    st.session_state.msgs.append({"role": "user", "content": q})
    try:
        client = OpenAI(api_key=st.secrets["API_KEY"], base_url="https://api.groq.com/openai/v1")
        r = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[{"role": "system", "content": SYSTEM}] + st.session_state.msgs[-5:],
            max_tokens=400
        )
        a = r.choices[0].message.content
    except:
        a = "المساعد غير متاح حالياً"
    st.session_state.msgs.append({"role": "assistant", "content": a})
    st.rerun()
