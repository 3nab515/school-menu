import streamlit as st

st.set_page_config(page_title="منيو المقصف", page_icon="🍴", layout="wide")

MENU = [
    ("🍳 البيض والفطائر", [("بيض عادي", 2), ("بيض جبن", 3), ("مسحب", 3), ("فطيرة بيض سادة", 4), ("فطيرة بيض جبن", 5), ("فطيرة بيض جبنتين", 6), ("فطيرة جبن سادة", 4), ("فطيرة نوتيلا", 5)]),
    ("🥪 الساندويتشات", [("جبن سادة", 2), ("ساندويتش نوتيلا", 3), ("كرواسون جبن", 2)]),
    ("🍟 البطاطس (بعد الانصراف فقط)", [("بطاطس صغير", 3), ("بطاطس كبير", 5)]),
    ("☕ المشروبات", [("عصيرات القبطان", 2), ("شاهي كرك", 2), ("شاهي عدني", 2), ("شاهي سادة", 2), ("نسكافه سادة", 2), ("نسكافه حليب", 3), ("ماء", 1)]),
    ("🍫 الحلويات", [("جلاكسي", 2), ("كتكات", 2), ("بسكوت نجمة", 2), ("بقية البسكويتات", 1)]),
]

st.markdown("""
<style>
.stApp{direction:rtl;background:#f4f6f8}
.hero{background:linear-gradient(135deg,#ff6b35,#f7931e);color:white;text-align:center;padding:40px 20px;border-radius:20px;margin-bottom:20px}
.note{background:#fff8e1;border-right:5px solid #ff9800;padding:12px 18px;border-radius:10px;margin-bottom:18px;color:#e65100;font-weight:600}
.fries-box{background:#fff3e0;border:2px solid #ff9800;border-radius:16px;padding:16px;margin:10px 0 20px}
.menu-card{background:white;border-radius:14px;padding:16px;margin-bottom:12px;box-shadow:0 4px 12px rgba(0,0,0,0.06)}
.price-badge{background:#ff6b35;color:white;padding:6px 14px;border-radius:50px;font-weight:700}
.cart-container{background:white;border-radius:18px;padding:20px;box-shadow:0 8px 25px rgba(0,0,0,0.08);position:sticky;top:20px}
.total-box{background:#fff3e0;border-radius:12px;padding:14px;text-align:center;margin:15px 0;font-size:1.3rem;font-weight:800;color:#e65100}
</style>
""", unsafe_allow_html=True)

if "cart" not in st.session_state:
    st.session_state.cart = {}

st.markdown('<div class="hero"><h1>🍴 منيو المقصف</h1><p>اختر أصنافك بسهولة وسرعة</p></div>', unsafe_allow_html=True)
st.markdown('<div class="note">📌 جميع الأصناف تُحضَّر عند الطلب | الكميات محدودة | البطاطس بعد الانصراف فقط</div>', unsafe_allow_html=True)

search = st.text_input("🔍 ابحث عن صنف")

col1, col2 = st.columns([2.3, 1])

with col1:
    for cat, items in MENU:
        filtered = [(n, p) for n, p in items if not search or search.lower() in n.lower()]
        if not filtered:
            continue
        if "بطاطس" in cat:
            st.markdown('<div class="fries-box">', unsafe_allow_html=True)
            st.subheader(cat)
            st.caption("⚠️ متوفرة بعد الانصراف فقط")
        else:
            st.subheader(cat)
        for name, price in filtered:
            st.markdown('<div class="menu-card">', unsafe_allow_html=True)
            c1, c2, c3, c4 = st.columns([3, 1, 1.2, 1])
            c1.write(f"**{name}**")
            c2.markdown(f'<span class="price-badge">{price} ريال</span>', unsafe_allow_html=True)
            qty = c3.number_input("كمية", 1, 10, 1, key=f"q_{name}", label_visibility="collapsed")
            if c4.button("أضف", key=f"a_{name}", use_container_width=True):
                st.session_state.cart[name] = st.session_state.cart.get(name, 0) + qty
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        if "بطاطس" in cat:
            st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="cart-container">', unsafe_allow_html=True)
    st.subheader("🛒 السلة")
    if st.session_state.cart:
        total = 0
        for name, qty in list(st.session_state.cart.items()):
            price = next(p for _, items in MENU for n, p in items if n == name)
            item_total = price * qty
            total += item_total
            c1, c2, c3 = st.columns([2.2, 1.5, 0.5])
            c1.write(f"**{name}**")
            c2.write(f"{qty} × {price} = {item_total} ريال")
            if c3.button("✕", key=f"d_{name}"):
                del st.session_state.cart[name]
                st.rerun()
        st.markdown(f'<div class="total-box">المجموع: {total} ريال</div>', unsafe_allow_html=True)
        if st.button("اطلب الآن", type="primary", use_container_width=True):
            st.success("تم تسجيل الطلب!")
            st.session_state.cart = {}
            st.rerun()
    else:
        st.info("السلة فارغة")
    st.markdown('</div>', unsafe_allow_html=True)
