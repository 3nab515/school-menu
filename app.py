import streamlit as st
from openai import OpenAI
from datetime import datetime

st.set_page_config(page_title="منيو المقصف", page_icon="🍴", layout="wide")

MENU = {
    "البيض والفطائر": [
        ("بيض عادي", 2), ("بيض جبن", 3), ("مسحب", 3),
        ("فطيرة بيض سادة", 4), ("فطيرة بيض جبن", 5),
        ("فطيرة بيض جبنتين", 6), ("فطيرة جبن سادة", 4), ("فطيرة نوتيلا", 5),
    ],
    "الساندويتشات": [
        ("جبن سادة", 2), ("ساندويتش نوتيلا", 3), ("كرواسون جبن", 2),
    ],
    "البطاطس": [
        ("بطاطس صغير", 3), ("بطاطس كبير", 5),
    ],
    "المشروبات": [
        ("عصيرات القبطان", 2), ("شاهي كرك", 2), ("شاهي عدني", 2),
        ("شاهي سادة", 2), ("نسكافه سادة", 2), ("نسكافه حليب", 3), ("ماء", 1),
    ],
    "البسكويتات والحلويات": [
        ("جلاكسي", 2), ("كتكات", 2), ("بسكوت نجمة", 2), ("بقية البسكويتات", 1),
    ],
}

if "cart" not in st.session_state:
    st.session_state.cart = {}
if "orders" not in st.session_state:
    st.session_state.orders = []
if "view" not in st.session_state:
    st.session_state.view = "الرئيسية"

st.title("🍴 منيو المقصف")
st.warning("⚠️ لا تغلق الصفحة عشان تحفظ طلباتك السابقة")
st.info("أنت مسؤول عن طلبك | الدفع والاستلام في المقصف")

# أزرار الفئات
st.subheader("اختر القسم")
cols = st.columns(len(MENU))
for i, cat in enumerate(MENU.keys()):
    if cols[i].button(cat):
        st.session_state.view = cat
        st.rerun()

if st.session_state.view != "الرئيسية":
    if st.button("← رجوع للرئيسية"):
        st.session_state.view = "الرئيسية"
        st.rerun()

col_menu, col_cart = st.columns([2.2, 1])

with col_menu:
    if st.session_state.view == "الرئيسية":
        st.write("اختر قسم من الأعلى عشان تشوف الأصناف")
    else:
        cat = st.session_state.view
        items = MENU[cat]
        st.subheader(cat)
        
        is_biscuit = "بسكويت" in cat or "حلويات" in cat
        if is_biscuit:
            st.error("اشتريها فوراً عند المقصف — لا يمكن طلبها من هنا")
        if "بطاطس" in cat:
            st.warning("⚠️ بعد الانصراف فقط")

        for name, price in items:
            c1, c2, c3, c4 = st.columns([3, 1, 1, 1])
            c1.write(f"**{name}**")
            c2.write(f"{price} ريال")
            if not is_biscuit:
                qty = c3.number_input("كمية", 1, 10, 1, key=f"q_{name}", label_visibility="collapsed")
                if c4.button("أضف", key=f"a_{name}"):
                    st.session_state.cart[name] = st.session_state.cart.get(name, 0) + qty
                    st.rerun()

with col_cart:
    with st.container(border=True):
        st.subheader("🛒 السلة")
        if st.session_state.cart:
            total = 0
            for name, qty in list(st.session_state.cart.items()):
                price = next(p for items in MENU.values() for n, p in items if n == name)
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
                if st.checkbox("متأكد من الطلب وراح تدفع؟"):
                    st.session_state.orders.append({
                        "time": datetime.now().strftime("%H:%M"),
                        "total": total,
                        "items": dict(st.session_state.cart)
                    })
                    st.success("تم الطلب! استلمه من المقصف")
                    st.session_state.cart = {}
                    st.rerun()
        else:
            st.info("السلة فارغة")
