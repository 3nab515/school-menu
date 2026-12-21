import streamlit as st
from openai import OpenAI
from datetime import datetime

st.set_page_config(page_title="منيو المقصف", page_icon="🍴", layout="wide")

MODEL = "openai/gpt-oss-120b"

MENU = [
    ("🍳 البيض والفطائر", [
        ("بيض عادي", 2), ("بيض جبن", 3), ("مسحب", 3),
        ("فطيرة بيض سادة", 4), ("فطيرة بيض جبن", 5),
        ("فطيرة بيض جبنتين", 6), ("فطيرة جبن سادة", 4), ("فطيرة نوتيلا", 5),
    ], True),
    ("🥪 الساندويتشات", [
        ("جبن سادة", 2), ("ساندويتش نوتيلا", 3), ("كرواسون جبن", 2),
    ], False),
    ("🍟 البطاطس (بعد الانصراف فقط)", [
        ("بطاطس صغير", 3), ("بطاطس كبير", 5),
    ], True),
    ("☕ المشروبات", [
        ("عصيرات القبطان", 2), ("شاهي كرك", 2), ("شاهي عدني", 2),
        ("شاهي سادة", 2), ("نسكافه سادة", 2), ("نسكافه حليب", 3), ("ماء", 1),
    ], False),
    ("🍫 الحلويات والبسكويت", [
        ("جلاكسي", 2), ("كتكات", 2), ("بسكوت نجمة", 2), ("بقية البسكويتات", 1),
    ], False),
]

if "cart" not in st.session_state:
    st.session_state.cart = {}
if "orders" not in st.session_state:
    st.session_state.orders = []
if "msgs" not in st.session_state:
    st.session_state.msgs = []

st.title("🍴 منيو المقصف")

st.warning("⚠️ لا تغلق الصفحة عشان تحفظ طلباتك ومشترياتك السابقة")
st.info("أنت مسؤول عن طلبك ويجب استلامه من المقصف | الدفع والاستلام في المقصف فقط")

# أزرار التنقل السريع
cols = st.columns(5)
sections = ["البيض", "الساندويتشات", "البطاطس", "المشروبات", "الحلويات"]
for i, sec in enumerate(sections):
    if cols[i].button(sec):
        st.session_state.scroll_to = sec

search = st.text_input("🔍 ابحث عن صنف")

col_menu, col_cart = st.columns([2.2, 1])

with col_menu:
    for cat, items, can_order in MENU:
        filtered = [(n, p) for n, p in items if not search or search.lower() in n.lower()]
        if not filtered:
            continue

        # خط ملون
        if "ساندويتش" in cat:
            st.markdown("<hr style='border: 3px solid #2196F3;'>", unsafe_allow_html=True)
        elif "بطاطس" in cat:
            st.markdown("<hr style='border: 3px solid #FF9800;'>", unsafe_allow_html=True)
        else:
            st.markdown("<hr style='border: 2px solid #ddd;'>", unsafe_allow_html=True)

        with st.container(border=True):
            st.subheader(cat)
            if not can_order:
                st.error("اشتريها فوراً عند المقصف — لا يمكن طلبها من هنا")
            if "بطاطس" in cat:
                st.warning("⚠️ بعد الانصراف فقط")

            for name, price in filtered:
                c1, c2, c3, c4 = st.columns([3, 1, 1, 1])
                c1.write(f"**{name}**")
                c2.write(f"{price} ريال")
                if can_order:
                    qty = c3.number_input("كمية", 1, 10, 1, key=f"q_{name}", label_visibility="collapsed")
                    if c4.button("أضف", key=f"a_{name}"):
                        st.session_state.cart[name] = st.session_state.cart.get(name, 0) + qty
                        st.rerun()
                else:
                    c3.write("")
                    c4.write("")

with col_cart:
    with st.container(border=True):
        st.subheader("🛒 السلة")
        if st.session_state.cart:
            total = 0
            for name, qty in list(st.session_state.cart.items()):
                price = next(p for _, items, _ in MENU for n, p in items if n == name)
                item_total = price * qty
                total += item_total
                c1, c2, c3 = st.columns([2, 2, 1])
                c1.write(name)
                c2.write(f"{qty} × {price} = {item_total}")
                if c3.button("✕", key=f"d_{name}"):
                    del st.session_state.cart[name]
                    st.rerun()
            st.metric("المجموع", f"{total} ريال")

            if st.button("اطلب الآن", type="primary", use_container_width=True):
                confirm = st.checkbox("هل هذه الأغراض التي تبي تشتريها وانت متأكد راح تدفع؟")
                if confirm:
                    order = {
                        "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
                        "items": dict(st.session_state.cart),
                        "total": total
                    }
                    st.session_state.orders.append(order)
                    st.success("تم تسجيل الطلب! استلمه من المقصف")
                    st.session_state.cart = {}
                    st.rerun()
                else:
                    st.warning("أكد الطلب أولاً")
        else:
            st.info("السلة فارغة")

if st.session_state.orders:
    with st.expander("سجل طلباتي السابقة"):
        for o in reversed(st.session_state.orders[-5:]):
            st.write(f"**{o['time']}** — {o['total']} ريال")

st.markdown("---")
st.subheader("💬 المساعد الذكي")
# ... (نفس كود المساعد السابق)
