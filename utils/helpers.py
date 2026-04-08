"""Shared helpers: badge HTML, export, filtering."""

import io
import streamlit as st
import pandas as pd


def badge(status: str) -> str:
    s = str(status or "").lower().replace(" ", "-")
    if s in ("applicable", "active", "approved", "closed"):
        return f'<span class="badge-applicable">{status}</span>'
    if s in ("conditional", "expiring", "open", "pending", "high", "under-review", "draft"):
        return f'<span class="badge-conditional">{status}</span>'
    if s in ("not-applicable", "not applicable", "medium", "low"):
        return f'<span class="badge-na">{"–" if "not" in s else status}</span>'
    return f'<span class="badge-na">{status}</span>'


def section_header(title: str, desc: str = "", action_html: str = ""):
    col1, col2 = st.columns([4, 1])
    with col1:
        st.markdown(f"### {title}")
        if desc:
            st.markdown(f'<p style="color:#9fb0c9;font-size:14px;margin-top:-8px">{desc}</p>', unsafe_allow_html=True)
    if action_html:
        with col2:
            st.markdown(f'<div style="text-align:right;padding-top:8px">{action_html}</div>', unsafe_allow_html=True)


def to_excel(sheets: dict) -> bytes:
    buf = io.BytesIO()
    try:
        with pd.ExcelWriter(buf, engine="openpyxl") as w:
            for name, df in sheets.items():
                df.to_excel(w, sheet_name=name[:31], index=False)
    except Exception:
        pass
    return buf.getvalue()


def export_btn(df: pd.DataFrame, filename: str, label: str = "Export CSV"):
    st.download_button(label, df.to_csv(index=False).encode(), f"{filename}.csv", "text/csv")


def page_filters(entities_df: pd.DataFrame) -> tuple:
    """Returns (search, entity_filter, regime_filter) from sidebar widgets."""
    col1, col2, col3 = st.columns([3, 2, 2])
    with col1:
        search = st.text_input("Search", placeholder="Search across all fields...", label_visibility="collapsed", key="global_search")
    with col2:
        entity_opts = ["All entities"] + entities_df["name"].tolist()
        entity = st.selectbox("Entity", entity_opts, label_visibility="collapsed", key="global_entity")
    with col3:
        regime_opts = ["All regimes"] + st.session_state.regimes
        regime = st.selectbox("Regime", regime_opts, label_visibility="collapsed", key="global_regime")
    return search.strip().lower(), entity, regime


def add_approval_item(item_type: str, submitted_by: str, entity: str, regime: str, summary: str, priority: str = "Medium"):
    """Add a new pending approval item to session state."""
    import pandas as pd
    new_row = pd.DataFrame([{
        "id": int(pd.Timestamp.now().timestamp()),
        "item_type": item_type,
        "submitted_by": submitted_by,
        "submission_date": pd.Timestamp.today().strftime("%Y-%m-%d"),
        "entity": entity, "regime": regime,
        "summary": summary, "priority": priority, "status": "Pending"
    }])
    st.session_state.approvals_df = pd.concat([new_row, st.session_state.approvals_df], ignore_index=True)
