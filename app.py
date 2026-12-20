import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="منيو المقصف", page_icon="🍴", layout="centered")

MODEL = "openai/gpt-oss-120b"

# ================= المنيو (عدّل هنا الأسعار والأصناف) =================
MENU = [
    ("🍳 البيض والفطائر", [
        ("بيض عادي", "2"),
        ("بيض جبن", "3"),
        ("مسحب", "3"),
        ("فطيرة بيض سادة", "4"),
        ("فطيرة بيض جبن", "5"),
        ("فطيرة بيض جبنتين (صفراء + بيضاء)", "6"),
        ("فطيرة جبن سادة", "4"),
        ("فطيرة نوتيلا", "5"),
    ]),
    ("🥪 الساندويتشات", [
        ("جبن سادة", "2"),
        ("ساندويتش نوتيلا", "3"),
        ("كرواسون جبن (بيضاء أو صفراء)", "2"),
    ]),
    ("🍟 البطاطس (بعد الانصراف)", [
        ("بطاطس صغير", "3"),
        ("بطاطس كبير", "5"),
    ]),
    ("☕ المشروبات", [
        ("عصيرات القبطان", "2"),
        ("شاهي كرك", "2"),
        ("شاهي عدني", "2"),
        ("شاهي سادة", "2"),
        ("نسكافه سادة", "2"),
        ("نسكافه حليب", "3"),
        ("ماء", "1"),
    ]),
    ("🍫 الحلويات والبسكويت", [
        ("جلاكسي", "2"),
        ("كتكات", "2"),
        ("بسكوت نجمة", "2"),
        ("بقية البسكويتات", "1"),
    ]),
]

NOTES = [
    "🧑‍🍳 جميع الأصناف تُحضَّر عند الطلب",
    "🍟 البطاطس تكون بعد الانصراف",
]

MENU_TEXT = "\n".join(
    f"[{cat}]\n" + "\n".join(f"- {n}: {p} ريال" for n, p in items)
    for cat, items in MENU
)
SYSTEM = f"""أنت مساعد ذكي لمقصف مدرسة، تجاوب الطلاب بالعربي بلهجة ودودة ومختصرة.
هذا المنيو الكامل مع الأسعار بالريال:
{MENU_TEXT}

ملاحظات: الأصناف تتحضر عند الطلب، والبطاطس تكون بعد الانصراف فقط.
- لا تخترع أصنافاً أو أسعاراً غير موجودة، وإذا سأل عن شي غير موجود قل إنه غير متوفر واقترح بديلاً.
- إذا ذكر ميزانية اقترح له وجبة تناسبها واحسب المجموع بدقة.
- هذا المنيو للعرض فقط، لا تستلم طلبات.
- لا تجب عن أي موضوع خارج المقصف والأكل."""

# ================= التصميم =================
st.markdown("""
<style>
.stApp { direction: rtl; }
.block-container { max-width: 760px; padding-top: 1.2rem; }
#MainMenu, footer, header { visibility: hidden; }
.hero { text-align:center; padding:26px 14px; border-radius:20px; color:#fff;
  background:linear-gradient(135deg,#ff9a3c 0%,#ff5e3a 100%); margin-bottom:14px;
  box-shadow:0 6px 18px rgba(255,94,58,.35); }
.hero h1 { margin:0; font-size:2rem; color:#fff; }
.hero p { margin:6px 0 0; opacity:.95; color:#fff; }
.note { display:inline-block; background:#fff3e6; color:#b34700; border:1px solid #ffd2a8;
  padding:6px 12px; border-radius:999px; margin:3px 3px; font-size:.9rem; }
.cat { font-size:1.25rem; font-weight:800; margin:22px 0 8px; padding-right:10px;
  border-right:5px solid #ff6a3c; }
.row { display:flex; justify-content:space-between; align-items:center; gap:10px;
  background:#ffffff; color:#222; border:1px solid #f0e6dc; border-radius:14px;
  padding:12px 16px; margin-bottom:8px; box-shadow:0 2px 6px rgba(0,0,0,.05); }
.row .n { font-weight:600; }
.row .p { background:#ff6a3c; color:#fff; font-weight:800; padding:4px 12px;
  border-radius:999px; white-space:nowrap; }
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="hero"><h1>🍴 منيو المقصف</h1>'
    '<p>تصفّح الأصناف والأسعار أو اسأل المساعد الذكي</p></div>',
    unsafe_allow_html=True,
)
st.markdown("".join(f'<span class="note">{n}</span>' for n in NOTES), unsafe_allow_html=True)

for cat, items in MENU:
    html = f'<div class="cat">{cat}</div>'
    for n, p in items:
        html += f'<div class="row"><span class="n">{n}</span><span class="p">{p} ريال</span></div>'
    st.markdown(html, unsafe_allow_html=True)

# ================= المساعد الذكي =================
st.markdown('<div class="cat">💬 اسأل المساعد الذكي</div>', unsafe_allow_html=True)
st.caption("مثال: معي 7 ريال وش آخذ؟ / وش أرخص فطيرة؟ / كم سعر نسكافه حليب؟")

if "msgs" not in st.session_state:
    st.session_state.msgs = []

for m in st.session_state.msgs:
    st.chat_message(m["role"]).write(m["content"])

if q := st.chat_input("اكتب سؤالك هنا..."):
    st.session_state.msgs.append({"role": "user", "content": q})
    st.chat_message("user").write(q)
    try:
        client = OpenAI(api_key=st.secrets["API_KEY"],
                        base_url="https://api.groq.com/openai/v1")
        r = client.chat.completions.create(
            model=MODEL, max_tokens=700,
            messages=[{"role": "system", "content": SYSTEM}] + st.session_state.msgs[-12:],
        )
        a = r.choices[0].message.content
    except Exception:
        a = "عذراً، المساعد غير متاح الحين. جرّب بعد شوي."
    st.session_state.msgs.append({"role": "assistant", "content": a})
    st.chat_message("assistant").write(a)
