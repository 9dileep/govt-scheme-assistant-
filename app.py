"""
Multilingual Government Scheme Assistant
Powered by LLMs + RAG + Multilingual Translation
"""

import streamlit as st
import os
from dotenv import load_dotenv

from utils.language_utils import detect_language, translate_text, SUPPORTED_LANGUAGES
from utils.rag_engine import RAGEngine
from utils.eligibility import EligibilityAnalyzer
from utils.scheme_data import SCHEMES

load_dotenv()

# ─────────────────────────────────────────────
# Page Config & Styling
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Gov Scheme Assistant",
    page_icon="🇮🇳",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700&family=Tiro+Devanagari+Hindi&display=swap');

:root {
    --saffron: #FF9933;
    --navy: #000080;
    --green: #138808;
    --white: #FFFFFF;
    --light-bg: #F5F7FF;
    --card-bg: #FFFFFF;
    --border: #E0E4F0;
    --text: #1a1a2e;
    --muted: #6B7280;
}

html, body, [class*="css"] {
    font-family: 'Noto Sans', sans-serif;
    color: var(--text);
}

/* Header banner */
.gov-header {
    background: linear-gradient(135deg, var(--navy) 0%, #0a0a5c 50%, var(--navy) 100%);
    color: white;
    padding: 1.5rem 2rem;
    border-radius: 12px;
    margin-bottom: 1.5rem;
    border-bottom: 4px solid var(--saffron);
    display: flex;
    align-items: center;
    gap: 1rem;
}

.gov-header h1 {
    font-size: 1.6rem;
    font-weight: 700;
    margin: 0;
    letter-spacing: 0.3px;
}

.gov-header p {
    font-size: 0.9rem;
    margin: 0.3rem 0 0;
    opacity: 0.8;
}

.tricolor-bar {
    height: 5px;
    background: linear-gradient(to right, var(--saffron) 33%, var(--white) 33%, var(--white) 66%, var(--green) 66%);
    border-radius: 4px;
    margin-bottom: 1.5rem;
}

/* Scheme cards */
.scheme-card {
    background: var(--card-bg);
    border: 1px solid var(--border);
    border-left: 4px solid var(--saffron);
    border-radius: 10px;
    padding: 1rem 1.2rem;
    margin-bottom: 0.8rem;
    box-shadow: 0 2px 8px rgba(0,0,128,0.06);
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}

.scheme-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(0,0,128,0.12);
}

.scheme-tag {
    display: inline-block;
    background: #EEF2FF;
    color: var(--navy);
    font-size: 0.72rem;
    font-weight: 600;
    padding: 2px 8px;
    border-radius: 20px;
    margin-right: 5px;
    margin-bottom: 4px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

/* Chat bubbles */
.chat-user {
    background: linear-gradient(135deg, var(--navy), #1a1a7c);
    color: white;
    padding: 0.8rem 1.1rem;
    border-radius: 18px 18px 4px 18px;
    max-width: 80%;
    margin-left: auto;
    margin-bottom: 0.8rem;
    font-size: 0.95rem;
    line-height: 1.5;
}

.chat-bot {
    background: var(--light-bg);
    border: 1px solid var(--border);
    color: var(--text);
    padding: 0.8rem 1.1rem;
    border-radius: 18px 18px 18px 4px;
    max-width: 85%;
    margin-bottom: 0.8rem;
    font-size: 0.95rem;
    line-height: 1.6;
}

.lang-badge {
    background: var(--saffron);
    color: white;
    font-size: 0.7rem;
    padding: 2px 7px;
    border-radius: 10px;
    margin-left: 8px;
    font-weight: 600;
    vertical-align: middle;
}

/* Eligibility */
.eligibility-yes {
    background: #ECFDF5;
    border: 1px solid #6EE7B7;
    border-left: 4px solid #10B981;
    color: #064E3B;
    padding: 0.8rem 1rem;
    border-radius: 8px;
    margin: 0.5rem 0;
}
.eligibility-no {
    background: #FFF7ED;
    border: 1px solid #FCD34D;
    border-left: 4px solid #F59E0B;
    color: #78350F;
    padding: 0.8rem 1rem;
    border-radius: 8px;
    margin: 0.5rem 0;
}
.eligibility-partial {
    background: #EFF6FF;
    border: 1px solid #93C5FD;
    border-left: 4px solid #3B82F6;
    color: #1E3A8A;
    padding: 0.8rem 1rem;
    border-radius: 8px;
    margin: 0.5rem 0;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #F0F2FF;
    border-right: 1px solid var(--border);
}

.stat-box {
    background: white;
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 0.7rem 1rem;
    text-align: center;
    margin-bottom: 0.5rem;
}
.stat-box .num { font-size: 1.8rem; font-weight: 700; color: var(--navy); }
.stat-box .lbl { font-size: 0.75rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.5px; }

/* Input area */
.stTextInput input, .stTextArea textarea {
    border: 2px solid var(--border);
    border-radius: 10px;
    font-family: 'Noto Sans', sans-serif;
    font-size: 0.95rem;
}
.stTextInput input:focus, .stTextArea textarea:focus {
    border-color: var(--navy) !important;
    box-shadow: 0 0 0 2px rgba(0,0,128,0.1) !important;
}

/* Buttons */
.stButton > button {
    background: var(--navy);
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: 600;
    letter-spacing: 0.3px;
    transition: background 0.2s, transform 0.1s;
}
.stButton > button:hover {
    background: #0a0a7c;
    transform: translateY(-1px);
}

/* Divider */
hr { border-color: var(--border); }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# Initialize session state
# ─────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "rag_engine" not in st.session_state:
    st.session_state.rag_engine = RAGEngine()
if "eligibility_analyzer" not in st.session_state:
    st.session_state.eligibility_analyzer = EligibilityAnalyzer()
if "user_profile" not in st.session_state:
    st.session_state.user_profile = {}
if "ui_language" not in st.session_state:
    st.session_state.ui_language = "en"

# ─────────────────────────────────────────────
# Sidebar
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 🇮🇳 Gov Scheme Assistant")
    st.markdown('<div class="tricolor-bar"></div>', unsafe_allow_html=True)

    # Stats
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""<div class="stat-box">
            <div class="num">{len(SCHEMES)}</div>
            <div class="lbl">Schemes</div>
        </div>""", unsafe_allow_html=True)
    with col2:
        st.markdown(f"""<div class="stat-box">
            <div class="num">{len(SUPPORTED_LANGUAGES)}</div>
            <div class="lbl">Languages</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("#### 🌐 Interface Language")
    ui_lang = st.selectbox(
        "Select language",
        options=list(SUPPORTED_LANGUAGES.keys()),
        format_func=lambda k: SUPPORTED_LANGUAGES[k],
        index=list(SUPPORTED_LANGUAGES.keys()).index(st.session_state.ui_language),
        label_visibility="collapsed"
    )
    st.session_state.ui_language = ui_lang

    st.markdown("---")
    st.markdown("#### 👤 Your Profile (for eligibility)")
    with st.form("profile_form"):
        age = st.number_input("Age", min_value=0, max_value=120, value=st.session_state.user_profile.get("age", 25), step=1)
        gender = st.selectbox("Gender", ["Male", "Female", "Other"], index=["Male","Female","Other"].index(st.session_state.user_profile.get("gender","Male")))
        category = st.selectbox("Category", ["General", "SC", "ST", "OBC", "EWS"], index=["General","SC","ST","OBC","EWS"].index(st.session_state.user_profile.get("category","General")))
        occupation = st.selectbox("Occupation", ["Student", "Farmer", "Salaried", "Self-employed", "Unemployed", "Other"], index=["Student","Farmer","Salaried","Self-employed","Unemployed","Other"].index(st.session_state.user_profile.get("occupation","Student")))
        annual_income = st.number_input("Annual Income (₹)", min_value=0, value=st.session_state.user_profile.get("annual_income", 200000), step=10000)
        state = st.text_input("State", value=st.session_state.user_profile.get("state", ""))
        save = st.form_submit_button("💾 Save Profile", use_container_width=True)
        if save:
            st.session_state.user_profile = {
                "age": age, "gender": gender, "category": category,
                "occupation": occupation, "annual_income": annual_income, "state": state
            }
            st.success("Profile saved!")

    st.markdown("---")
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")
    st.markdown("#### 🔍 Scheme Categories")
    categories = sorted(set(s["category"] for s in SCHEMES))
    for cat in categories:
        count = sum(1 for s in SCHEMES if s["category"] == cat)
        st.markdown(f"- **{cat}** ({count})")

# ─────────────────────────────────────────────
# Main Layout
# ─────────────────────────────────────────────
st.markdown("""
<div class="gov-header">
  <div style="font-size:2.5rem">🏛️</div>
  <div>
    <h1>Multilingual Government Scheme Assistant</h1>
    <p>Powered by AI · Ask in any language · Get instant guidance on welfare schemes</p>
  </div>
</div>
""", unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["💬 Chat Assistant", "📋 Browse Schemes", "✅ Check Eligibility"])

# ─────────────────────────────────────────────
# TAB 1 – Chat
# ─────────────────────────────────────────────
with tab1:
    chat_container = st.container()
    with chat_container:
        if not st.session_state.messages:
            st.markdown("""
            <div class="chat-bot">
            🙏 <strong>Welcome!</strong> I'm your Government Scheme Assistant.<br><br>
            You can ask me about any government welfare scheme — in <strong>Hindi, English, Telugu, Tamil, Bengali</strong>, or any other Indian language.<br><br>
            <em>Examples:</em><br>
            • "What schemes are available for farmers?"<br>
            • "किसानों के लिए कौन सी योजनाएं हैं?"<br>
            • "Am I eligible for PM Kisan?"<br>
            • "How to apply for Mudra loan?"
            </div>
            """, unsafe_allow_html=True)

        for msg in st.session_state.messages:
            if msg["role"] == "user":
                lang_label = msg.get("detected_lang", "")
                lang_name = SUPPORTED_LANGUAGES.get(lang_label, lang_label)
                badge = f'<span class="lang-badge">{lang_name}</span>' if lang_label and lang_label != "en" else ""
                st.markdown(f'<div class="chat-user">{msg["content"]}{badge}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="chat-bot">{msg["content"]}</div>', unsafe_allow_html=True)

    # Input
    with st.form("chat_form", clear_on_submit=True):
        col_input, col_btn = st.columns([5, 1])
        with col_input:
            user_input = st.text_input(
                "Ask about any scheme...",
                placeholder="Type in English, Hindi, Telugu, Tamil... any language",
                label_visibility="collapsed"
            )
        with col_btn:
            submitted = st.form_submit_button("Send ➤", use_container_width=True)

    if submitted and user_input.strip():
        # Detect language
        detected_lang = detect_language(user_input)

        # Translate to English for processing
        english_query = user_input
        if detected_lang != "en":
            english_query = translate_text(user_input, src=detected_lang, dest="en")

        # RAG retrieval
        relevant_schemes = st.session_state.rag_engine.retrieve(english_query)

        # Generate answer
        answer_en = st.session_state.rag_engine.generate_answer(
            query=english_query,
            schemes=relevant_schemes,
            user_profile=st.session_state.user_profile
        )

        # Translate answer back to user's language
        answer_out = answer_en
        if detected_lang != "en":
            answer_out = translate_text(answer_en, src="en", dest=detected_lang)

        # Store messages
        st.session_state.messages.append({
            "role": "user",
            "content": user_input,
            "detected_lang": detected_lang
        })
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer_out
        })
        st.rerun()

# ─────────────────────────────────────────────
# TAB 2 – Browse Schemes
# ─────────────────────────────────────────────
with tab2:
    st.markdown("### 📋 All Government Schemes")

    # Filter bar
    col_search, col_cat, col_who = st.columns([3, 2, 2])
    with col_search:
        search_term = st.text_input("🔍 Search schemes", placeholder="e.g. farmer, student, loan...")
    with col_cat:
        all_cats = ["All"] + sorted(set(s["category"] for s in SCHEMES))
        filter_cat = st.selectbox("Category", all_cats)
    with col_who:
        all_beneficiaries = ["All", "Farmers", "Students", "Women", "Youth", "Senior Citizens", "Entrepreneurs"]
        filter_who = st.selectbox("Beneficiary", all_beneficiaries)

    # Filter schemes
    filtered = SCHEMES
    if search_term:
        q = search_term.lower()
        filtered = [s for s in filtered if q in s["name"].lower() or q in s["description"].lower() or any(q in tag.lower() for tag in s.get("tags", []))]
    if filter_cat != "All":
        filtered = [s for s in filtered if s["category"] == filter_cat]
    if filter_who != "All":
        filtered = [s for s in filtered if filter_who.lower() in [t.lower() for t in s.get("tags", [])]]

    st.markdown(f"*Showing {len(filtered)} of {len(SCHEMES)} schemes*")

    for scheme in filtered:
        tags_html = "".join(f'<span class="scheme-tag">{t}</span>' for t in scheme.get("tags", []))
        st.markdown(f"""
        <div class="scheme-card">
            <strong style="font-size:1.05rem">{scheme['name']}</strong>
            <span style="color:#6B7280;font-size:0.85rem;margin-left:8px">({scheme['category']})</span><br>
            <p style="margin:0.4rem 0 0.5rem;color:#374151;font-size:0.9rem">{scheme['description']}</p>
            {tags_html}<br>
            <span style="font-size:0.82rem;color:#6B7280">
                🏦 <b>Benefit:</b> {scheme.get('benefit','—')} &nbsp;|&nbsp;
                📄 <b>Ministry:</b> {scheme.get('ministry','—')}
            </span>
        </div>
        """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
# TAB 3 – Eligibility Checker
# ─────────────────────────────────────────────
with tab3:
    st.markdown("### ✅ Eligibility Checker")
    st.info("Fill in your profile in the sidebar, then select a scheme below to check eligibility instantly.")

    if not st.session_state.user_profile:
        st.warning("⚠️ Please fill in your profile in the **sidebar** first.")
    else:
        profile = st.session_state.user_profile
        st.markdown(f"""
        **Your Profile:** Age {profile.get('age')}, {profile.get('gender')}, {profile.get('category')},
        {profile.get('occupation')}, Annual Income ₹{profile.get('annual_income', 0):,}, State: {profile.get('state', 'Not specified')}
        """)

        selected_scheme_name = st.selectbox("Select a scheme to check eligibility", [s["name"] for s in SCHEMES])
        selected_scheme = next(s for s in SCHEMES if s["name"] == selected_scheme_name)

        result = st.session_state.eligibility_analyzer.check(profile, selected_scheme)

        # Color-coded result
        status_class = {
            "eligible": "eligibility-yes",
            "not_eligible": "eligibility-no",
            "partial": "eligibility-partial"
        }.get(result["status"], "eligibility-partial")

        icon = {"eligible": "✅", "not_eligible": "⚠️", "partial": "🔵"}.get(result["status"], "🔵")
        label = {"eligible": "You are likely eligible!", "not_eligible": "You may not be eligible", "partial": "Partially eligible / More info needed"}.get(result["status"], "")

        st.markdown(f"""
        <div class="{status_class}">
            {icon} <strong>{label}</strong><br>
            <span style="font-size:0.9rem">{result['reason']}</span>
        </div>
        """, unsafe_allow_html=True)

        # Details
        with st.expander("📋 Scheme Details & How to Apply"):
            st.markdown(f"**{selected_scheme['name']}**")
            st.markdown(selected_scheme["description"])
            st.markdown(f"**Benefit:** {selected_scheme.get('benefit','—')}")
            st.markdown(f"**Ministry:** {selected_scheme.get('ministry','—')}")
            if "apply_url" in selected_scheme:
                st.markdown(f"**Apply at:** [{selected_scheme['apply_url']}]({selected_scheme['apply_url']})")
            if "documents" in selected_scheme:
                st.markdown("**Documents Required:**")
                for doc in selected_scheme["documents"]:
                    st.markdown(f"  - {doc}")
            if "eligibility_criteria" in selected_scheme:
                st.markdown("**Eligibility Criteria:**")
                for crit in selected_scheme["eligibility_criteria"]:
                    st.markdown(f"  - {crit}")
