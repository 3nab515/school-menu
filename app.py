import streamlit as st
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
    "البسكويتات": [
        ("جلاكسي", 2), ("كتكات", 2), ("بسكوت نجمة", 2), ("بقية البسكويتات", 1),
    ],
}

if "cart" not in st.session_state:
    st.session_state.cart = {}
if "view" not in st.session_state:
    st.session_state.view = "الرئيسية"

st.title("🍴 منيو المقصف")
st.warning("لا تغلق الصفحة عشان تحفظ طلباتك السابقة")
st.info("أنت مسؤول عن طلبك | الدفع والاستلام في المقصف")

if st.session_state.view == "الرئيسية":
    st.subheader("اختر القسم")
    cols = st.columns(5)
    for i, cat in enumerate(MENU.keys()):
        if cols[i].button(cat, use_container_width=True):
            st.session_state.view = cat
            st.rerun()
else:
    if st.button("رجوع"):
        st.session_state.view = "الرئيسية"
        st.rerun()

col1, col2 = st.columns([2, 1])

with col1:
    if st.session_state.view != "الرئيسية":
        cat = st.session_state.view
        st.subheader(cat)
        if "بسكويت" in cat:
            st.error("اشتريها فورا عند المقصف")
        for name, price in MENU[cat]:
            c1, c2, c3, c4 = st.columns([3, 1, 1, 1])
            c1.write(name)
            c2.write(str(price) + " ريال")
            if "بسكويت" not in cat:
                qty = c3.number_input("كمية", 1, 10, 1, key="q"+name, label_visibility="collapsed")
                if c4.button("أضف", key="a"+name):
                    st.session_state.cart[name] = st.session_state.cart.get(name, 0) + qty
                    st.rerun()

with col2:
    st.subheader("السلة")
    if st.session_state.cart:
        total = 0
        for name, qty in list(st.session_state.cart.items()):
            price = 0
            for items in MENU.values():
                for n, p in items:
                    if n == name:
                        price = p
                        break
            item_total = price * qty
            total += item_total
            c1, c2, c3 = st.columns([2, 2, 1])
            c1.write(name)
            c2.write(str(qty) + " × " + str(price))
            if c3.button("حذف", key="d"+name):
                del st.session_state.cart[name]
                st.rerun()
        st.write("المجموع: " + str(total) + " ريال")
        if st.button("اطلب الآن"):
            st.success("تم الطلب")
            st.session_state.cart = {}
            st.rerun()
    else:
        st.info("السلة فارغة")
