import streamlit as st
from openai import OpenAI
from datetime import datetime
import random

st.set_page_config(page_title="منيو المقصف", page_icon="🍴", layout="centered")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(180deg, #f0f7ff 0%, #e6f3ff 40%, #fff8f0 100%);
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

MENU_TEXT = "\n".join(f"{cat}: " + ", ".join(f"{n} ({p})" for n, p in items) for cat, items in MENU.items())

if "cart" not in st.session_state:
    st.session_state.cart = {}
if "view" not in st.session_state:
    st.session_state.view = "الرئيسية"
if "msgs" not in st.session_state:
    st.session_state.msgs = []
if "all_orders" not in st.session_state:
    st.session_state.all_orders = []
if "completed_orders" not in st.session_state:
    st.session_state.completed_orders = []
if "last_order_number" not in st.session_state:
    st.session_state.last_order_number = None
if "owner_logged_in" not in st.session_state:
    st.session_state.owner_logged_in = False

col1, col2 = st.columns([4, 1])
with col1:
    if not st.session_state.owner_logged_in:
        st.title("🍴 منيو المقصف")
with col2:
    if not st.session_state.owner_logged_in:
        with st.popover("دخول المقصف"):
            pwd = st.text_input("كلمة السر", type="password")
            if st.button("دخول"):
                if pwd == "123123":
                    st.session_state.owner_logged_in = True
                    st.rerun()
                else:
                    st.error("غلط")
    else:
        if st.button("خروج"):
            st.session_state.owner_logged_in = False
            st.rerun()

# صفحة راعي المقصف
if st.session_state.owner_logged_in:
    st.title("📋 لوحة راعي المقصف")
    
    total_orders = len(st.session_state.all_orders) + len(st.session_state.completed_orders)
    total_sales = sum(o["total"] for o in st.session_state.all_orders) + sum(o["total"] for o in st.session_state.completed_orders)
    
    c1, c2 = st.columns(2)
    c1.metric("إجمالي طلبات اليوم", total_orders)
    c2.metric("إجمالي المبيعات", f"{total_sales} ريال")
    
    st.subheader("الطلبات الحالية")
    if not st.session_state.all_orders:
        st.info("لا توجد طلبات حالياً")
    else:
        for order in reversed(st.session_state.all_orders):
            st.markdown(f"""
            <div class="order-card">
                <h3 style="margin:0; color:#FF6B35;">طلب #{order['number']}</h3>
                <p style="margin:5px 0; font-size:1.1rem;">{order['time']}</p>
                <p style="margin:8px 0;">{order['items']}</p>
                <h4 style="margin:5px 0; color:#333;">المجموع: {order['total']} ريال</h4>
            </div>
            """, unsafe_allow_html=True)
            if st.button("✅ مكتمل", key=f"done_{order['number']}"):
                st.session_state.completed_orders.append(order)
                st.session_state.all_orders = [o for o in st.session_state.all_orders if o["number"] != order["number"]]
                st.rerun()
    st.stop()

# واجهة الطالب
st.warning("⚠️ لا تغلق الصفحة عشان تحفظ طلباتك")
st.info("الدفع والاستلام في المقصف | أنت مسؤول عن طلبك")

if st.session_state.last_order_number:
    completed_nums = [o["number"] for o in st.session_state.completed_orders]
    if st.session_state.last_order_number in completed_nums:
        st.success("✅ تم إكمال طلبك! تفضل استلمه")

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

if st.session_state.last_order_number and st.session_state.last_order_number not in [o["number"] for o in st.session_state.completed_orders]:
    st.markdown(f"""
    <div class="confirm-box">
        <h2 style="color:#4CAF50;margin:0;">تم الطلب بنجاح!</h2>
        <h1 style="font-size:2.8rem;margin:15px 0;color:#333;">رقم طلبك</h1>
        <h1 style="font-size:4.5rem;margin:0;color:#FF6B35;">{st.session_state.last_order_number}</h1>
        <p style="font-size:1.15rem;margin-top:20px;color:#555;">
            الدفع والاستلام في المقصف<br>لا تنسى رقم طلبك
        </p>
    </div>
    """, unsafe_allow_html=True)
    if st.button("طلب جديد"):
        st.session_state.last_order_number = None
        st.rerun()

elif st.session_state.cart:
    total = 0
    items_list = []
    for name, qty in st.session_state.cart.items():
        price = next((p for items in MENU.values() for n, p in items if n == name), 0)
        total += price * qty
        items_list.append(f"{name} × {qty}")
        st.write(f"{name} × {qty} = {price*qty} ريال")
    st.success(f"المجموع: {total} ريال")

    confirm = st.checkbox("متأكد من الطلب وراح تدفع في المقصف؟")
    if st.button("اطلب الآن", type="primary", disabled=not confirm):
        order_number = int(datetime.now().strftime("%H%M%S")) % 900 + 100 + random.randint(0, 9)
        st.session_state.all_orders.append({
            "number": order_number,
            "time": datetime.now().strftime("%H:%M"),
            "items": " | ".join(items_list),
            "total": total
        })
        st.session_state.last_order_number = order_number
        st.session_state.cart = {}
        st.rerun()
else:
    st.info("السلة فارغة")

st.divider()
st.subheader("💬 المساعد الذكي")

history = ""
if st.session_state.all_orders or st.session_state.completed_orders:
    all_totals = [o["total"] for o in st.session_state.all_orders + st.session_state.completed_orders]
    history = "صرف سابق: " + ", ".join(str(t) for t in all_totals[-3:]) + " ريال"

SYSTEM = f"أنت مساعد مقصف. المنيو: {MENU_TEXT}. {history}. إذا صرف كثير نصحه يخفف. جاوب باختصار."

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
        a = "المساعد غير متاح"
    st.session_state.msgs.append({"role": "assistant", "content": a})
    st.rerun()
