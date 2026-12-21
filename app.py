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
.stApp { direction: rtl; background: linear-gradient(180deg, #f8f9fa 0%, #eef2f5 100%); }
.block-container { max-width: 1300px; padding-top: 1.5rem; }
.hero {
    background: linear-gradient(135deg, #ff6b35 0%, #ff8c42 50%, #f7931e 100%);
    color: white; text-align: center; padding: 50px 30px; border-radius: 24px;
    margin-bottom: 24px; box-shadow: 0 15px 40px rgba(255, 107, 53, 0.35);
}
.hero h1 { margin: 0; font-size: 3rem; font-weight: 800; }
.note {
    background: #fff9e6; border: 1px solid #ffe0b2; border-right: 6px solid #ff9800;
    padding: 14px 20px; border-radius: 12px; margin-bottom: 20px;
    font-weight: 600; color: #e65100;
}
.category { font-size: 1.5rem; font-weight: 800; margin: 28px 0 14px; }
.fries {
    background: linear-gradient(135deg, #fff3e0, #ffe0b2);
    border: 2px solid #ff9800; border-radius: 18px; padding: 18px; margin: 8px 0 22px;
}
.card {
    background: white; border-radius: 16px; padding: 18px 20px; margin-bottom: 14px;
    box-shadow: 0 6px 16px rgba(0,0,0,0.07); border: 1px solid #f0f0f0;
}
.badge {
    background: linear-gradient(135deg, #ff6b35, #ff8c42);
    color: white; padding: 7px 16px; border-radius: 50px; font-weight: 700;
}
.cart {
    background: white; border-radius: 20px; padding: 22px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.1); position: sticky; top: 20px;
}
.total {
    background: linear-gradient(135deg, #ff6b35, #f7931e);
    color: white; border-radius: 14px; padding: 16px; text-align: center;
    margin: 16px 0; font-size: 1.4rem; font-weight: 800;
}
</style>
""", unsafe_allow_html=True)

if "cart" not in st.session_state:
    st.session_state.cart = {}

st.markdown('<div class="hero"><h1>منيو المقصف</h1><p>اختر أصنافك بسهولة وسرعة</p></div>', unsafe_allow_html=True)
st.markdown('<div class="note">جميع الأصناف تحضر عند الطلب | الكميات محدودة | البطاطس بعد الانصراف فقط</div>', unsafe_allow_html=True)

search = st.text_input("ابحث عن صنف", placeholder="مثال: فطيرة، شاهي، بطاطس")

col1, col2 = st.columns([2.4, 1])

with col1:
    for cat, items in MENU:
        filtered = [(n, p) for n, p in items if not search or search.lower() in n.lower()]
        if not filtered:
            continue

        if "بطاطس" in cat:
            st.markdown('<div class="fries">', unsafe_allow_html=True)
            st.markdown(f'<div class="category">{cat}</div>', unsafe_allow_html=True)
            st.caption("متوفرة بعد الانصراف فقط")
        else:
            st.markdown(f'<div class="category">{cat}</div>', unsafe_allow_html=True)

        for name, price in filtered:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            c1, c2, c3, c4 = st.columns([3.3, 1, 1.2, 1])
            with c1:
                st.write(f"**{name}**")
            with c2:
                st.markdown(f'<span class="badge">{price} ريال</span>', unsafe_allow_html=True)
            with c3:
                qty = st.number_input("كمية", 1, 10, 1, key=f"q_{name}", label_visibility="collapsed")
            with c4:
                if st.button("أضف", key=f"a_{name}", use_container_width=True):
                    st.session_state.cart[name] = st.session_state.cart.get(name, 0) + qty
                    st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)

        if "بطاطس" in cat:
            st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="cart">', unsafe_allow_html=True)
    st.markdown("### السل
