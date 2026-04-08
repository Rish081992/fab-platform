"""
FAB Regulatory Reporting Platform
Run: streamlit run app.py
"""

import streamlit as st
from utils.session import init_session_state, authenticate_user, logout, current_role, can_edit, can_approve, is_admin
from utils.theme import inject_css

st.set_page_config(
    page_title="FAB Regulatory Platform",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_css()
init_session_state()

# ═══════════════════════════════════════════════════════════
# LOGIN SCREEN
# ═══════════════════════════════════════════════════════════
if not st.session_state.get("authenticated"):
    st.markdown("""
    <div style="max-width:400px;margin:80px auto 0;text-align:center">
        <div style="font-size:36px;margin-bottom:8px">⚖️</div>
        <div class="brand-title" style="font-size:24px">FAB Regulatory Platform</div>
        <div class="brand-sub" style="margin-bottom:32px">Global Markets Regulatory Reporting</div>
    </div>
    """, unsafe_allow_html=True)

    col_l, col_m, col_r = st.columns([1, 2, 1])
    with col_m:
        with st.form("login_form"):
            st.markdown("**Sign in**")
            username = st.text_input("Username", placeholder="e.g. sarah, james, ahmed, viewer")
            password = st.text_input("Password", type="password", placeholder="Password")
            submitted = st.form_submit_button("Sign in →", use_container_width=True)

        if submitted:
            user = authenticate_user(username, password)
            if user:
                st.session_state.authenticated = True
                st.session_state.username      = username
                st.session_state.user_name     = user["name"]
                st.session_state.user_role     = user["role"]
                st.rerun()
            else:
                st.error("Invalid username or password.")

        st.markdown("""
        <div style="margin-top:20px;padding:14px;background:rgba(8,18,31,.6);border:1px solid #21324d;border-radius:12px;font-size:12px;color:#9fb0c9;line-height:2">
            <strong style="color:#e8eef8">Demo credentials</strong><br>
            viewer / viewer123 &nbsp;→&nbsp; CXO Viewer (read-only)<br>
            sarah / sarah123 &nbsp;→&nbsp; Compliance Editor<br>
            james / james123 &nbsp;→&nbsp; Approver<br>
            ahmed / ahmed123 &nbsp;→&nbsp; Admin
        </div>
        """, unsafe_allow_html=True)
    st.stop()

# ═══════════════════════════════════════════════════════════
# SIDEBAR
# ═══════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown(f"""
    <div style="padding:4px 0 12px">
        <div class="brand-title">⚖️ FAB Regulatory</div>
        <div class="brand-sub">Global Markets Platform</div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # User card
    role = current_role()
    st.markdown(f"""
    <div style="padding:10px 0 14px">
        <div style="font-size:13px;font-weight:600;color:#fff">{st.session_state.user_name}</div>
        <div class="role-pill">{role}</div>
        <div style="font-size:11px;color:#9fb0c9;margin-top:6px;line-height:1.5">
            {"✏️ Can edit &nbsp;|&nbsp;" if can_edit() else "👁️ Read-only &nbsp;|&nbsp;"}
            {"✅ Can approve &nbsp;|&nbsp;" if can_approve() else ""}
            {"🔧 Admin" if is_admin() else ""}
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # Navigation — items shown based on role
    nav_items = [
        ("📊  Executive Dashboard",      "dashboard"),
        ("🗺️  Entity Heatmap",            "heatmap"),
        ("🔬  Instrument Field Explorer", "fields"),
        ("🛡️  Exemptions Tracker",        "exemptions"),
        ("📋  Decision Log",              "decisions"),
        ("✅  Pending Approvals",          "approvals"),
    ]
    if is_admin():
        nav_items.append(("⚙️  Reference Data Admin", "admin"))
    nav_items.append(("📥  Bulk Upload / Import",  "upload"))

    nav_labels = [n[0] for n in nav_items]
    nav_keys   = [n[1] for n in nav_items]

    selection = st.radio("Navigation", nav_labels, label_visibility="collapsed")
    active_key = nav_keys[nav_labels.index(selection)]

    st.divider()

    # Global filters
    st.markdown('<div style="font-size:11px;text-transform:uppercase;letter-spacing:.1em;color:#9fb0c9;margin-bottom:8px">Filters</div>', unsafe_allow_html=True)
    entity_opts = ["All entities"] + st.session_state.entities_df["name"].tolist()
    regime_opts = ["All regimes"]  + st.session_state.regimes

    g_entity = st.selectbox("Entity",  entity_opts, key="g_entity")
    g_regime = st.selectbox("Regime",  regime_opts, key="g_regime")
    g_search = st.text_input("Search", placeholder="Search...", key="g_search")

    st.divider()
    if st.button("Sign out", use_container_width=True):
        logout()

# ═══════════════════════════════════════════════════════════
# ROUTE TO PAGE
# ═══════════════════════════════════════════════════════════
if active_key == "dashboard":
    from pages.dashboard import render; render()
elif active_key == "heatmap":
    from pages.heatmap import render; render()
elif active_key == "fields":
    from pages.fields import render; render()
elif active_key == "exemptions":
    from pages.exemptions import render; render()
elif active_key == "decisions":
    from pages.decisions import render; render()
elif active_key == "approvals":
    from pages.approvals import render; render()
elif active_key == "admin":
    from pages.admin import render; render()
elif active_key == "upload":
    from pages.upload import render; render()
