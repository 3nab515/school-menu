import streamlit as st
from openai import OpenAI
from datetime import datetime
import random

st.set_page_config(page_title="منيو المقصف", page_icon="🍴", layout="centered")

st.markdown("""
<style>
html, body, [data-testid="stAppViewContainer"], .stApp {
    background: linear-gradient(180deg, #f0f7ff 0%, #e6f3ff 50%, #fff8f0 100%) !important;
    background-attachment: fixed !important;
}
[data-testid="stHeader"] {
    background: transparent !important;
}
.confirm-box {
    background: white;
    border: 3px solid #4CAF50;
    border-radius: 20px;
    padding: 40px;
    text-align: center;
    margin: 30px auto;
    max-width: 420px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.15);
}
.order-card {
    background: #fff;
    border-left: 8px solid #FF6B35;
    border-radius: 12px;
    padding: 20px;
    margin: 15px 0;
    box-shadow: 0 4px 12px rgba(0,0,0,0.1);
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

MENU_TEXT = "\n".join(f"{k}: " + ", ".join(f"{n}({p})" for n,p in v) for k,v in MENU.items())

if "cart" not in st.session_state: st.session_state.cart = {}
if "view" not in st.session_state: st.session_state.view = "الرئيسية"
if "msgs" not in st.session_state: st.session_state.msgs = []
if "all_orders" not in st.session_state: st.session_state.all_orders = []
if "completed_orders" not in st.session_state: st.session_state.completed_orders = []
if "last_order_number" not in st.session_state: st.session_state.last_order_number = None
if "owner_logged_in" not in st.session_state: st.session_state.owner_logged_in = False

c1, c2 = st.columns([4,1])
with c1:
    if not st.session_state.owner_logged_in:
        st.title("🍴 منيو المقصف")
with c2:
    if not st.session_state.owner_logged_in:
        with st.popover("دخول المقصف"):
            pwd = st.text_input("كلمة السر", type="password")
            if st.button("دخول") and pwd == "123123":
                st.session_state.owner_logged_in = True
                st.rerun()
            elif pwd:
                st.error("غلط")
    else:
        if st.button("خروج"):
            st.session_state.owner_logged_in = False
            st.rerun()

if st.session_state.owner_logged_in:
    st.title("📋 لوحة راعي المقصف")
    all_o = st.session_state.all_orders + st.session_state.completed_orders
    st.metric("إجمالي طلبات اليوم", len(all_o))
    st.metric("إجمالي المبيعات", f"{sum(o['total'] for o in all_o)} ريال")
    st.subheader("الطلبات الحالية")
    if not st.session_state.all_orders:
        st.info("لا توجد طلبات حالياً")
    for order in reversed(st.session_state.all_orders):
        html = '<div class="order-card"><h3 style="color:#FF6B35;margin:0">طلب #' + str(order["number"]) + '</h3><p>' + order["time"] + '</p><p>' + order["items"] + '</p><h4>المجموع: ' + str(order["total"]) + ' ريال</h4></div>'
        st.markdown(html, unsafe_allow_html=True)
        if st.button("✅ مكتمل", key="d" + str(order["number"])):
            st.session_state.completed_orders.append(order)
            st.session_state.all_orders = [o for o in st.session_state.all_orders if o["number"] != order["number"]]
            st.rerun()
    st.stop()

st.warning("⚠️ لا تغلق الصفحة عشان تحفظ طلباتك")
st.info("الدفع والاستلام في المقصف | أنت مسؤول عن طلبك")

if st.session_state.last_order_number and st.session_state.last_order_number in [o["number"] for o in st.session_state.completed_orders]:
    st.success("✅ تم إكمال طلبك! تفضل استلمه")

if st.session_state.view == "الرئيسية":
    st.subheader("اختر القسم")
    for cat in MENU:
        if st.button(cat, use_container_width=True):
            st.session_state.view = cat
            st.rerun()
else:
    if st.button("← رجوع", use_container_width=True):
        st.session_state.view = "الرئيسية"
        st.rerun()
    cat = st.session_state.view
    if cat not in MENU:
        st.session_state.view = "الرئيسية"
        st.rerun()
    st.subheader(cat)
    if "بطاطس" in cat: st.error("في الصرف فقط — لا يمكنك الطلب الآن")
    if "بسكويت" in cat: st.error("اشتريها فوراً عند المقصف")
    can = "بطاطس" not in cat and "بسكويت" not in cat
    for name, price in MENU[cat]:
        a,b,c = st.columns([3,1,1])
        a.write("**" + name + "**")
        b.write(str(price) + " ريال")
        if can and c.button("أضف", key="a" + name):
            st.session_state.cart[name] = st.session_state.cart.get(name,0)+1
            st.rerun()

st.divider()
st.subheader("🛒 السلة")

if st.session_state.last_order_number and st.session_state.last_order_number not in [o["number"] for o in st.session_state.completed_orders]:
    html_confirm = '<div class="confirm-box"><h2 style="color:#4CAF50">تم الطلب بنجاح!</h2><h1>رقم طلبك</h1><h1 style="font-size:4rem;color:#FF6B35">' + str(st.session_state.last_order_number) + '</h1><p>الدفع والاستلام في المقصف<br>لا تنسى رقم طلبك</p></div>'
    st.markdown(html_confirm, unsafe_allow_html=True)
    if st.button("طلب جديد"):
        st.session_state.last_order_number = None
        st.rerun()
elif st.session_state.cart:
    total = 0
    items_txt = []
    for n,q in st.session_state.cart.items():
        p = next((pr for its in MENU.values() for nm,pr in its if nm==n),0)
        total += p*q
        items_txt.append(n + " × " + str(q))
        st.write(n + " × " + str(q) + " = " + str(p*q) + " ريال")
    st.success("المجموع: " + str(total) + " ريال")
    if st.checkbox("متأكد؟") and st.button("اطلب الآن", type="primary"):
        num = int(datetime.now().strftime("%H%M%S"))%900+100
        st.session_state.all_orders.append({"number":num,"time":datetime.now().strftime("%H:%M"),"items":" | ".join(items_txt),"total":total})
        st.session_state.last_order_number = num
        st.session_state.cart = {}
        st.rerun()
else:
    st.info("السلة فارغة")

st.divider()
st.subheader("💬 المساعد الذكي")
for m in st.session_state.msgs:
    st.chat_message(m["role"]).write(m["content"])
if q := st.chat_input("اسأل..."):
    st.session_state.msgs.append({"role":"user","content":q})
    try:
        client = OpenAI(api_key=st.secrets["API_KEY"], base_url="https://api.groq.com/openai/v1")
        a = client.chat.completions.create(model="openai/gpt-oss-120b", messages=[{"role":"system","content":"مساعد مقصف. المنيو: " + MENU_TEXT}] + st.session_state.msgs[-4:], max_tokens=300).choices[0].message.content
    except:
        a = "غير متاح"
    st.session_state.msgs.append({"role":"assistant","content":a})
    st.rerun()
