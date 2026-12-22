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

# تسجيل الدخول
col1, col2 = st.columns([4, 1])
with col1:
    if not st.session_state.owner_logged_in:
        st.title("🍴 منيو المقصف")
with col2:
    if not st.session_state.owner_logged_in:
        with st.popover("دخول المقصف"):
            pwd = st.text_input("كلمة السر", type="password", key="pwd")
            if st.button("دخول", key="login_btn"):
                if pwd == "123123":
                    st.session_state.owner_logged_in = True
                    st.rerun()
                else:
                    st.error("غلط")
    else:
        if st.button("خروج"):
            st.session_state.owner_logged_in = False
            st.rerun()

# ==================== صفحة راعي المقصف ====================
if st.session_state.owner_logged_in:
    st.title("📋 لوحة راعي المقصف")
    
    today_orders = st.session_state.all_orders
    total_today = sum(o["total"] for o in today_orders)
    st.metric("عدد الطلبات اليوم", len(today_orders))
    st.metric("مجموع الم
