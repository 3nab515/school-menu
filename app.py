import streamlit as st

st.set_page_config(page_title="منيو المقصف", page_icon="🍴", layout="wide")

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

st.markdown("""
<style>
.stApp { direction: rtl; background: #f4f6f8; }
.block-container { max-width: 1200px; padding-top: 1rem; }
.hero {
    background: linear-gradient(135deg, #ff6b35 0%, #f7931e 100%);
    color: white; text-align: center; padding: 40px 20px;
    border-radius: 20px; margin-bottom: 20px;
    box-shadow: 0 10px 30px rgba(255,107,53,0.3);
}
.hero h1 { margin: 0; font-size: 2.6rem; font-weight: 800; }
.note {
    background: #fff8e1; border-right: 5px solid #ff9800;
    padding: 12px 18px; border-radius: 10px; margin-bottom: 18px;
    font-weight: 600; color: #e65100;
}
.category-title { font-size: 1.4rem; font-weight: 800; margin: 25px 0 12px; }
.fries-box {
    background: #fff3e0; border: 2px solid #ff9800;
    border-radius: 16px; padding: 16px; margin: 10px 0 20px;
}
.menu-card {
    background: white; border-radius: 14px; padding: 16px;
    margin-bottom: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.06);
    border: 1px solid #eee;
}
.price-badge {
    background: #
