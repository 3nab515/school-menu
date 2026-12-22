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
</style>
""", unsafe_allow_html=True)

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
        st.title("منيو المقصف")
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

if st.session_state.owner_logged_in:
    st.title("لوحة راعي المقصف")
    today_orders = st.session_state.all_orders
    total_today = sum(o["total"] for o in today_orders)
    st.metric("عدد الطلبات", len(today_orders))
    st.metric("مجموع المبيعات", str(total_today) + " ريال")
    
    st.subheader("الطلبات الحالية")
    if not today_orders:
        st.info("لا توجد طلبات")
    else:
        for order in reversed(today_orders):
            with st.container(border=True):
                st.write("طلب رقم " + str(order["number"]) + " — " + order["time"])
                st.write(order["items"])
                st.write("المجموع: " + str(order["total"]) + " ريال")
                if st.button("مكتمل", key="done_" + str(order["number"])):
                    st.session_state.completed_orders.append(order)
                    st.session_state.all_orders = [o for o in st.session_state.all_orders if o["number"] != order["number"]]
                    st.rerun()
    st.stop()

st.warning("لا تغلق الصفحة عشان تحفظ طلباتك")
st.info("الدفع والاستلام في المقصف")

if st.session_state.last_order_number:
    completed_nums = [o["number"] for o in st.session_state.completed_orders]
    if st.session_state.last_order_number in completed_nums:
        st.success("تم إكمال طلبك")

if st.session_state.view == "الرئيسية":
    st.subheader("اختر القسم")
    for cat in MENU.keys():
        if st.button(cat, use_container_width=True):
            st.session_state.view = cat
            st.rerun()
else:
    if st.button("رجوع", use_container_width=True):
        st.session_state.view = "الرئيسية"
        st.rerun()

    cat = st.session_state.view
    st.subheader(cat)
    if "بطاطس" in cat:
        st.error("في الصرف فقط")
    elif "بسكويت" in cat:
        st.error("اشتريها فورا عند المقصف")

    can_order = "بطاطس" not in cat and "بسكويت" not in cat
    for name, price in MENU[cat]:
        c1, c2, c3 = st.columns([3, 1, 1])
        c1.write(name)
        c2.write(str(price) + " ريال")
        if can_order and c3.button("أضف", key="a" + name):
            st.session_state.cart[name] = st.session_state.cart.get(name, 0) + 1
            st.rerun()

st.divider()
st.subheader("السلة")

if st.session_state.last_order_number and st.session_state.last_order_number not in [o["number"] for o in st.session_state.completed_orders]:
    st.success("تم الطلب! رقم طلبك: " + str(st.session_state.last_order_number))
    st.info("الدفع والاستلام في المقصف")
    if st.button("طلب جديد"):
        st.session_state.last_order_number = None
        st.rerun()

elif st.session_state.cart:
    total = 0
    items_list = []
    for name, qty in st.session_state.cart.items():
        price = 0
        for items in MENU.values():
            for n, p in items:
                if n == name:
                    price = p
        total += price * qty
        items_list.append(name + " × " + str(qty))
        st.write(name + " × " + str(qty) + " = " + str(price * qty) + " ريال")
    st.success("المجموع: " + str(total) + " ريال")

    confirm = st.checkbox("متأكد من الطلب؟")
    if st.button("اطلب الآن", disabled=not confirm):
        order_number = int(datetime.now().strftime("%H%M%S")) % 900 + 100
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
