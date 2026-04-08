"""Page: Exemptions Tracker."""
import streamlit as st
import pandas as pd
from utils.helpers import badge, section_header, add_approval_item, export_btn
from utils.session import can_edit, current_role


def render():
    df = st.session_state.exemptions_df.copy()
    g_entity = st.session_state.get("g_entity","All entities")
    g_regime = st.session_state.get("g_regime","All regimes")
    g_search = st.session_state.get("g_search","").lower()

    section_header("Exemptions Tracker", "Maintain legal basis, expiry, ownership, and review workflow for exemptions.")

    if g_entity != "All entities": df = df[df["entity"] == g_entity]
    if g_regime != "All regimes":  df = df[df["regime"] == g_regime]
    if g_search:
        df = df[df.apply(lambda r: g_search in " ".join(str(v) for v in r.values).lower(), axis=1)]

    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Total Exemptions", len(st.session_state.exemptions_df))
    c2.metric("Active",           len(st.session_state.exemptions_df[st.session_state.exemptions_df["status"]=="Active"]))
    c3.metric("Expiring",         len(st.session_state.exemptions_df[st.session_state.exemptions_df["status"]=="Expiring"]))
    c4.metric("Under Review",     len(st.session_state.exemptions_df[st.session_state.exemptions_df["approval_status"]=="Under Review"]))

    st.markdown("---")

    if df.empty:
        st.info("No exemptions match the current filters.")
    else:
        action_col = can_edit()
        cols_def = ["entity","regime","exemption","law_reference","owner","expiry","status","approval_status"]
        headers  = ["Entity","Regime","Exemption","Law Reference","Owner","Expiry","Status","Approval"]
        if action_col: headers.append("Action")

        head_html = "".join(f"<th>{h}</th>" for h in headers)
        rows_html = ""
        for _, row in df.iterrows():
            cells = "".join(f"<td>{row[c]}</td>" for c in cols_def[:-2])
            cells += f"<td>{badge(row['status'])}</td><td>{badge(row['approval_status'])}</td>"
            if action_col:
                cells += f'<td><span style="font-size:12px;color:#9fb0c9">Edit via form ↓</span></td>'
            rows_html += f"<tr>{cells}</tr>"

        st.markdown(f"""
        <div style="background:rgba(8,18,31,.78);border:1px solid #21324d;border-radius:14px;overflow:auto">
        <table class="htable">
          <thead><tr>{head_html}</tr></thead>
          <tbody>{rows_html}</tbody>
        </table></div>""", unsafe_allow_html=True)

    st.markdown("---")

    if can_edit():
        with st.expander("➕ Add Exemption"):
            with st.form("add_exemption"):
                f1,f2 = st.columns(2)
                entity    = f1.selectbox("Entity", st.session_state.entities_df["name"].tolist())
                regime    = f2.selectbox("Regime", st.session_state.regimes)
                exemption = st.text_input("Exemption Name")
                f3,f4 = st.columns(2)
                law_ref   = f3.text_input("Law Reference")
                owner     = f4.text_input("Owner", value=st.session_state.user_name)
                f5,f6 = st.columns(2)
                expiry    = f5.text_input("Expiry Date (YYYY-MM-DD)")
                status    = f6.selectbox("Status", ["Active","Expiring","Pending"])
                notes     = st.text_area("Notes", height=70)
                if st.form_submit_button("Add & Submit for Approval"):
                    if entity and regime and exemption:
                        new_row = pd.DataFrame([{
                            "id": int(pd.Timestamp.now().timestamp()),
                            "entity": entity, "regime": regime, "exemption": exemption,
                            "law_reference": law_ref, "owner": owner or current_role(),
                            "expiry": expiry, "status": status, "notes": notes,
                            "approval_status": "Draft"
                        }])
                        st.session_state.exemptions_df = pd.concat([new_row, st.session_state.exemptions_df], ignore_index=True)
                        add_approval_item("New Exemption", current_role(), entity, regime, f"New exemption: {exemption}", "Medium")
                        st.success("✅ Exemption added and submitted for approval.")
                        st.rerun()

    export_btn(st.session_state.exemptions_df, "exemptions")
