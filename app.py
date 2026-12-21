import streamlit as st

st.set_page_config(page_title="منيو المقصف", page_icon="🍴", layout="centered")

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

if "cart" not in st.session_state:
    st.session_state.cart = {}
if "view" not in st.session_state:
    st.session_state.view = "الرئيسية"

st.title("🍴 منيو المقصف")
st.warning("لا تغلق الصفحة عشان تحفظ طلباتك")
st.info("الدفع والاستلام في المقصف")

if st.session_state.view == "الرئيسية":
    st.subheader("اختر القسم")
    for cat in MENU.keys():
        if st.button(cat, use_container_width=True, key=cat):
            st.session_state.view = cat
            st.rerun()
else:
    if st.button("← رجوع", use_container_width=True):
        st.session_state.view = "الرئيسية"
        st.rerun()

    cat = st.session_state.view
    st.subheader(cat)

    if "بطاطس" in cat:
        st.error("🍟 البطاطس في الصرف فقط — لا يمكنك الطلب الآن")
    elif "بسكويت" in cat:
        st.error("اشتريها فوراً عند المقصف")

    can_order = "بطاطس" not in cat and "بسكويت" not in cat

    for name, price in MENU[cat]:
        c1, c2, c3 = st.columns([3, 1, 1])
        c1.write(f"**{name}**")
        c2.write(f"{price} ريال")
        if can_order:
            if c3.button("أضف", key="add_"+name):
                st.session_state.cart[name] = st.session_state.cart.get(name, 0) + 1
                st.rerun()

st.divider()
st.subheader("🛒 السلة")
if st.session_state.cart:
    total = 0
    for name, qty in st.session_state.cart.items():
        price = 0
        for items in MENU.values():
            for n, p in items:
                if n == name:
                    price = p
        total += price * qty
        st.write(f"{name} × {qty} = {price * qty} ريال")
    st.success(f"المجموع: {total} ريال")
    if st.button("اطلب الآن", type="primary"):
        st.success("تم الطلب")
        st.session_state.cart = {}
        st.rerun()
else:
    st.info("السلة فارغة")
