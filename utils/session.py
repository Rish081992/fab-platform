"""
Session state initialisation + authentication helpers.
Swap authenticate_user() with Azure AD / LDAP / OAuth for production SSO.
"""

import streamlit as st
from data.defaults import (
    get_entities, get_heatmap, get_products,
    get_exemptions, get_decisions, get_approvals,
    get_users, USERS, ROLE_PERMISSIONS, REGIMES, ROLES
)


# ── Auth ─────────────────────────────────────────────────────

def authenticate_user(username: str, password: str) -> dict | None:
    """
    Returns user dict if credentials valid, else None.
    Production: replace with Azure AD token validation or LDAP bind.
    """
    u = USERS.get(username.lower())
    if u and u["password"] == password:
        return u
    return None


def logout():
    for k in ["authenticated","username","user_name","user_role"]:
        st.session_state.pop(k, None)
    st.rerun()


def current_role() -> str:
    return st.session_state.get("user_role", "CXO Viewer")


def can_edit() -> bool:
    return ROLE_PERMISSIONS[current_role()]["can_edit"]


def can_approve() -> bool:
    return ROLE_PERMISSIONS[current_role()]["can_approve"]


def is_admin() -> bool:
    return ROLE_PERMISSIONS[current_role()]["is_admin"]


# ── Session state init ────────────────────────────────────────

def init_session_state():
    if "entities_df"   not in st.session_state: st.session_state.entities_df   = get_entities()
    if "heatmap"       not in st.session_state: st.session_state.heatmap        = get_heatmap()
    if "products_df"   not in st.session_state: st.session_state.products_df    = get_products()
    if "exemptions_df" not in st.session_state: st.session_state.exemptions_df  = get_exemptions()
    if "decisions_df"  not in st.session_state: st.session_state.decisions_df   = get_decisions()
    if "approvals_df"  not in st.session_state: st.session_state.approvals_df   = get_approvals()
    if "users_df"      not in st.session_state: st.session_state.users_df       = get_users()
    if "regimes"       not in st.session_state: st.session_state.regimes        = REGIMES
    if "selected_detail" not in st.session_state:
        st.session_state.selected_detail = None
    if "authenticated" not in st.session_state: st.session_state.authenticated  = False
