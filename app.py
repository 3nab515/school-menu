import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="منيو المقصف", page_icon="🍴", layout="wide")

MODEL = "openai/gpt-oss-120b"

MENU = [
    ("🍳 البيض والفطائر", [
        ("بيض عادي", 2),
        ("بيض جبن", 3),
        ("مسحب", 3),
        ("فطيرة بيض سادة", 4),
        ("فطيرة بيض جبن", 5),
        ("فطيرة بيض جبنتين", 6),
        ("فطيرة جبن سادة", 4),
        ("فطيرة نوتيلا", 5),
    ]),
    ("🥪 الساندويتشات", [
        ("جبن سادة", 2),
        ("ساندويتش نوتيلا", 3),
        ("كرواسون جبن", 2),
    ]),
    ("🍟 البطاطس (بعد الانصراف فقط)", [
        ("بطاطس صغير", 3),
        ("بطاطس كبير", 5),
    ]),
    ("☕ المشروبات", [
        ("عصيرات القبطان", 2),
        ("شاهي كرك", 2),
        ("شاهي عدني", 2),
        ("شاهي سادة", 2),
        ("نسكافه سادة", 2),
        ("نسكافه حليب", 3),
        ("ماء", 1),
    ]),
    ("🍫 الحلويات", [
        ("جلاكسي", 2),
        ("كتكات", 2),
        ("بسكوت نجمة", 2),
        ("بقية البسكويتات", 1),
    ]),
]

MENU_TEXT = "\n".join(
    f"[{cat}]\n" + "\n".join(f"- {n}: {p} ريال" for n, p in items)
    for cat, items in MENU
)

SYSTEM = f"""أنت مساعد ذكي لمقصف مدرسة، تجاوب الطلاب بالعربي بلهجة ودودة ومختصرة.
هذا المنيو الكامل مع الأسعار بالريال:
{MENU_TEXT}

ملاحظات مهمة: 
- جميع الأصناف تُحضَّر عند الطلب فقط.
- الكميات محدودة.
- البطاطس تكون بعد الانصراف فقط.
- لا تخترع أصنافاً أو أسعاراً غير موجودة.
- إذا ذكر ميزانية اقترح له وجبة تناسبها واحسب المجموع بدقة."""

st.markdown("""
<style>
.stApp { direction: rtl; background-color: #f8f9fa; }
.block-container { max-width: 1100px; }
.hero {
    text-align: center; padding: 28px 20px; border-radius: 16px; color: white;
    background: linear-gradient(135deg, #ff6b35 0%, #f7931e 100%);
    margin-bottom: 18px; box-shadow: 0 4px 15px rgba(255,107,53,0.3);
}
.fries-section {
    background: #fff3e0; border: 2px solid #ff9800; border-radius: 12px;
    padding: 12px; margin: 15px 0;
}
.menu-card {
    background: white; border-radius: 12px; padding: 14px; margin-bottom: 10px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.06); border: 1px solid #eee;
}
.price-badge {
    background: #ff6b35; color: white; padding: 4px 12px;
    border-radius: 20px; font-weight: bold; font-size: 0.9rem;
}
.cart-box {
    background: white; border-radius: 12px; padding: 16px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.1); position: sticky; top: 20px;
}
.note {
    background: #fff8e1; color: #e65100; padding: 10px 16px;
    border-radius: 8px; font-weight: 600; margin-bottom: 12px; font-size: 0.95rem;
}
</style>
""", unsafe_allow_html=True)

if "cart" not in st.session_state:
    st.session_state.cart = {}

if "msgs" not in st.session_state:
    st.session_state.msgs = []

st.markdown('<div class="hero"><h1>🍴 منيو المقصف</h1><p>اختر أصنافك بسهولة أو اسأل المساعد الذكي</p></div>', unsafe_allow_html=True)

st.markdown('<div class="note">📌 جميع الأصناف تُحضَّر عند الطلب فقط &nbsp;&nbsp;|&nbsp;&nbsp; الكميات محدودة &nbsp;&nbsp;|&nbsp;&nbsp; البطاطس بعد الانصراف فقط</div>', unsafe_allow_html=True)

search = st.text_input("🔍 ابحث عن صنف...", placeholder="مثلاً: فطيرة، شاهي، بطاطس")

col_menu, col_cart = st.columns([2.2, 1])

with col_menu:
    for cat, items in MENU:
        filtered = [(n, p) for n, p in items if not search or search.lower() in n.lower()]
        if not filtered:
            continue

        if "بطاطس" in cat:
            st.markdown('<div class="fries-section">', unsafe_allow_html=True)
            st.subheader(cat)
            st.caption("⚠️ متوفرة بعد الانصراف فقط — الكميات محدودة")
        else:
            st.subheader(cat)

        for name, price in filtered:
            st.markdown('<div class="menu-card">', unsafe_allow_html=True)
            c1, c2, c3, c4 = st.columns([3, 1, 1.3, 1.1])
            with c1:
                st.write(f"**{name}**")
            with c2:
                st.markdown(f'<span class="price-badge">{price} ريال</span>', unsafe_allow_html=True)
            with c3:
                qty = st.number_input("الكمية", min_value=1, max_value=10, value=1, key=f"qty_{name}", label_visibility="collapsed")
            with c4:
                if st.button("أضف", key=f"add_{name}", use_container_width=True):
                    st.session_state.cart[name] = st.session_state.cart.get(name, 0) + qty
                    st.toast(f"تم إضافة {qty} × {name}")
                    st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)

        if "بطاطس" in cat:
            st.markdown('</div>', unsafe_allow_html=True)

with col_cart:
    st.markdown('<div class="cart-box">', unsafe_allow_html=True)
    st.subheader("🛒 السلة")

    if st.session_state.cart:
        total = 0
        for name, qty in list(st.session_state.cart.items()):
            price = next(p for _, items in MENU for n, p in items if n == name)
            item_total = price * qty
            total += item_total

            c1, c2, c3 = st.columns([2.2, 1, 0.5])
            with c1:
                st.write(f"{name}")
            with c2:
                st.write(f"{qty} × {price}")
            with c3:
                if st.button("🗑️", key=f"del_{name}"):
                    del st.session_state.cart[name]
                    st.rerun()

        st.divider()
        st.metric("المجموع", f"{total} ريال")

        if st.button("اطلب الآن", type="primary", use_container_width=True):
            order_lines = [f"- {n} × {q} = {q * next(p for _, items in MENU for nn, p in items if nn == n)} ريال" 
                           for n, q in st.session_state.cart.items()]
            order_text = "\n".join(order_lines)
            st.session_state.last_order = order_text
            st.session_state.cart = {}
            st.success("✅ تم تسجيل الطلب بنجاح!")
            st.code(order_text, language="text")
            st.info("انسخ الطلب وأرسله لراعي المقصف")
            st.rerun()
    else:
        st.info("السلة فاضية\nاختر أصناف من القائمة")

    st.markdown('</div>', unsafe_allow_html=True)

# المساعد الذكي
st.markdown("---")
st.subheader("💬 اسأل المساعد الذكي")

for m in st.session_state.msgs:
    with st.chat_message(m["role"]):
        st.write(m["content"])

if q := st.chat_input("اكتب سؤالك هنا..."):
    st.session_state.msgs.append({"role": "user", "content": q})
    cart_info = ""
    if st.session_state.cart:
        cart_info = "\n\nالسلة الحالية:\n" + "\n".join([f"- {n} × {q}" for n, q in st.session_state.cart.items()])
    try:
        client = OpenAI(api_key=st.secrets["API_KEY"], base_url="https://api.groq.com/openai/v1")
        messages = [{"role": "system", "content": SYSTEM + cart_info}] + st.session_state.msgs[-8:]
        r = client.chat.completions.create(model=MODEL, max_tokens=600, messages=messages)
        a = r.choices[0].message.content
    except Exception:
        a = "عذراً، المساعد غير متاح حالياً."
    st.session_state.msgs.append({"role": "assistant", "content": a})
    st.rerun()
