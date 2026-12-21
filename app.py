import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="منيو المقصف", page_icon="🍴", layout="wide")

MODEL = "openai/gpt-oss-120b"

MENU = [
    ("🍳 البيض والفطائر", [
        ("بيض عادي", 2), ("بيض جبن", 3), ("مسحب", 3),
        ("فطيرة بيض سادة", 4), ("فطيرة بيض جبن", 5),
        ("فطيرة بيض جبنتين", 6), ("فطيرة جبن سادة", 4), ("فطيرة نوتيلا", 5),
    ]),
    ("🥪 الساندويتشات", [
        ("جبن سادة", 2), ("ساندويتش نوتيلا", 3), ("كرواسون جبن", 2),
    ]),
    ("🍟 البطاطس (بعد الانصراف فقط)", [
        ("بطاطس صغير", 3), ("بطاطس كبير", 5),
    ]),
    ("☕ المشروبات", [
        ("عصيرات القبطان", 2), ("شاهي كرك", 2), ("شاهي عدني", 2),
        ("شاهي سادة", 2), ("نسكافه سادة", 2), ("نسكافه حليب", 3), ("ماء", 1),
    ]),
    ("🍫 الحلويات", [
        ("جلاكسي", 2), ("كتكات", 2), ("بسكوت نجمة", 2), ("بقية البسكويتات", 1),
    ]),
]

MENU_TEXT = "\n".join(
    f"[{cat}]\n" + "\n".join(f"- {n}: {p} ريال" for n, p in items)
    for cat, items in MENU
)

SYSTEM = f"""أنت مساعد ذكي لمقصف مدرسة، تجاوب الطلاب بالعربي بلهجة ودودة ومختصرة.
هذا المنيو الكامل مع الأسعار بالريال:
{MENU_TEXT}

ملاحظات: الأصناف تتحضر عند الطلب، والبطاطس تكون بعد الانصراف فقط، والكميات محدودة.
- لا تخترع أصنافاً أو أسعاراً غير موجودة.
- إذا ذكر ميزانية اقترح له وجبة تناسبها واحسب المجموع بدقة.
- لا تجب عن أي موضوع خارج المقصف والأكل."""

if "cart" not in st.session_state:
    st.session_state.cart = {}

if "msgs" not in st.session_state:
    st.session_state.msgs = []

st.title("🍴 منيو المقصف")
st.info("جميع الأصناف تُحضَّر عند الطلب | الكميات محدودة | البطاطس بعد الانصراف فقط")

search = st.text_input("🔍 ابحث عن صنف", placeholder="مثال: فطيرة، شاهي، بطاطس")

col_menu, col_cart = st.columns([2.2, 1])

with col_menu:
    for cat, items in MENU:
        filtered = [(n, p) for n, p in items if not search or search.lower() in n.lower()]
        if not filtered:
            continue

        with st.container(border=True):
            st.subheader(cat)
            if "بطاطس" in cat:
                st.warning("⚠️ متوفرة بعد الانصراف فقط")

            for name, price in filtered:
                c1, c2, c3, c4 = st.columns([3, 1, 1, 1])
                with c1:
                    st.write(f"**{name}**")
                with c2:
                    st.write(f"{price} ريال")
                with c3:
                    qty = st.number_input("كمية", 1, 10, 1, key=f"q_{name}", label_visibility="collapsed")
                with c4:
                    if st.button("أضف", key=f"a_{name}", use_container_width=True):
                        st.session_state.cart[name] = st.session_state.cart.get(name, 0) + qty
                        st.rerun()

with col_cart:
    with st.container(border=True):
        st.subheader("🛒 السلة")
        if st.session_state.cart:
            total = 0
            for name, qty in list(st.session_state.cart.items()):
                price = next(p for _, items in MENU for n, p in items if n == name)
                item_total = price * qty
                total += item_total

                c1, c2, c3 = st.columns([2, 2, 1])
                with c1:
                    st.write(name)
                with c2:
                    st.write(f"{qty} × {price} = {item_total}")
                with c3:
                    if st.button("✕", key=f"d_{name}"):
                        del st.session_state.cart[name]
                        st.rerun()

            st.metric("المجموع", f"{total} ريال")

            if st.button("اطلب الآن", type="primary", use_container_width=True):
                st.success("تم تسجيل الطلب بنجاح!")
                st.session_state.cart = {}
                st.rerun()
        else:
            st.info("السلة فارغة")

# ================= المساعد الذكي =================
st.markdown("---")
st.subheader("💬 اسأل المساعد الذكي")

for m in st.session_state.msgs:
    with st.chat_message(m["role"]):
        st.write(m["content"])

if q := st.chat_input("اكتب سؤالك هنا... (مثال: معي 7 ريال وش آخذ؟)"):
    st.session_state.msgs.append({"role": "user", "content": q})
    
    cart_info = ""
    if st.session_state.cart:
        cart_info = "\n\nالسلة الحالية:\n" + "\n".join([f"- {n} × {qty}" for n, qty in st.session_state.cart.items()])
    
    try:
        client = OpenAI(api_key=st.secrets["API_KEY"], base_url="https://api.groq.com/openai/v1")
        messages = [{"role": "system", "content": SYSTEM + cart_info}] + st.session_state.msgs[-8:]
        r = client.chat.completions.create(model=MODEL, max_tokens=600, messages=messages)
        a = r.choices[0].message.content
    except Exception:
        a = "عذراً، المساعد غير متاح حالياً."
    
    st.session_state.msgs.append({"role": "assistant", "content": a})
    st.rerun()
