"""Page: Reference Data Admin — Admin only."""
import streamlit as st
import pandas as pd
from utils.helpers import badge, section_header, export_btn
from utils.session import is_admin
from data.defaults import ROLES


def render():
    if not is_admin():
        st.markdown('<div class="danger-box">🔒 This page is restricted to Admin role only.</div>', unsafe_allow_html=True)
        return

    section_header("Reference Data Admin", "Admin-only configuration for entities, regimes, users, and master data.")

    tab1, tab2, tab3, tab4 = st.tabs(["🏦 Entities", "⚖️ Regimes", "👥 Users & Roles", "🔄 Reset Data"])

    # ── Entities ─────────────────────────────────────────────
    with tab1:
        st.markdown("#### Entities")
        edited = st.data_editor(
            st.session_state.entities_df[["name","location","type","regulator","jurisdiction"]],
            column_config={
                "name":         st.column_config.TextColumn("Entity Name", width="medium"),
                "location":     st.column_config.TextColumn("Location"),
                "type":         st.column_config.SelectboxColumn("Type", options=["Head Office","Branch","Subsidiary","Representative Office"]),
                "regulator":    st.column_config.TextColumn("Regulator"),
                "jurisdiction": st.column_config.TextColumn("Jurisdiction"),
            },
            use_container_width=True,
            num_rows="dynamic",
            key="admin_entities_editor",
        )
        if st.button("Save Entity Changes"):
            for col in edited.columns:
                st.session_state.entities_df[col] = edited[col].values
            st.success("✅ Entity data updated.")

    # ── Regimes ───────────────────────────────────────────────
    with tab2:
        st.markdown("#### Regimes")
        for i, r in enumerate(st.session_state.regimes):
            c1, c2 = st.columns([5, 1])
            c1.markdown(f"**{r}**")
            if c2.button("Remove", key=f"rm_regime_{i}"):
                st.session_state.regimes.pop(i)
                st.rerun()
        st.markdown("---")
        with st.form("add_regime"):
            new_regime = st.text_input("Add New Regime", placeholder="e.g. ASIC (AU)")
            if st.form_submit_button("Add Regime") and new_regime:
                if new_regime not in st.session_state.regimes:
                    st.session_state.regimes.append(new_regime)
                    for eid in st.session_state.heatmap:
                        st.session_state.heatmap[eid][new_regime] = "Not Applicable"
                    st.success(f"✅ Regime '{new_regime}' added.")
                    st.rerun()

    # ── Users ─────────────────────────────────────────────────
    with tab3:
        st.markdown("#### Users & Roles")
        edited_users = st.data_editor(
            st.session_state.users_df,
            column_config={
                "name":     st.column_config.TextColumn("Name", width="medium"),
                "role":     st.column_config.SelectboxColumn("Role", options=ROLES),
                "username": st.column_config.TextColumn("Username"),
            },
            use_container_width=True,
            num_rows="dynamic",
            key="admin_users_editor",
        )
        if st.button("Save User Changes"):
            st.session_state.users_df = edited_users
            st.success("✅ User data updated. Note: password changes require editing data/defaults.py.")

        st.markdown("""
        <div class="warn-box">
        <strong>Production note:</strong> For real deployments, replace USERS dict in data/defaults.py
        with Azure AD authentication, LDAP, or OAuth2. Users would then log in with their corporate SSO
        credentials and roles would be managed via Azure AD groups.
        </div>""", unsafe_allow_html=True)

    # ── Reset ─────────────────────────────────────────────────
    with tab4:
        st.markdown("#### Reset All Data to Defaults")
        st.warning("⚠️ This will overwrite all changes made in this session.")
        if st.button("🔄 Reset Everything", type="primary"):
            from data.defaults import get_entities, get_heatmap, get_products, get_exemptions, get_decisions, get_approvals, get_users, REGIMES
            st.session_state.entities_df   = get_entities()
            st.session_state.heatmap       = get_heatmap()
            st.session_state.products_df   = get_products()
            st.session_state.exemptions_df = get_exemptions()
            st.session_state.decisions_df  = get_decisions()
            st.session_state.approvals_df  = get_approvals()
            st.session_state.users_df      = get_users()
            st.session_state.regimes       = REGIMES
            st.success("✅ All data reset to defaults.")
            st.rerun()
