"""Page: Decision Log."""
import streamlit as st
import pandas as pd
from utils.helpers import badge, section_header, add_approval_item, export_btn
from utils.session import can_edit, current_role


def render():
    df = st.session_state.decisions_df.copy()
    g_entity = st.session_state.get("g_entity","All entities")
    g_regime = st.session_state.get("g_regime","All regimes")
    g_search = st.session_state.get("g_search","").lower()

    section_header("Decision Log", "Preserve interpretation history, rationale, ownership, and closure status.")

    if g_entity != "All entities": df = df[df["entity"] == g_entity]
    if g_regime != "All regimes":  df = df[df["regime"] == g_regime]
    if g_search:
        df = df[df.apply(lambda r: g_search in " ".join(str(v) for v in r.values).lower(), axis=1)]

    c1,c2,c3 = st.columns(3)
    c1.metric("Total Decisions", len(st.session_state.decisions_df))
    c2.metric("Open",            len(st.session_state.decisions_df[st.session_state.decisions_df["status"]=="Open"]))
    c3.metric("Closed",          len(st.session_state.decisions_df[st.session_state.decisions_df["status"]=="Closed"]))

    st.markdown("---")

    if df.empty:
        st.info("No decisions match the current filters.")
    else:
        cols = st.columns(2)
        for i, (_, row) in enumerate(df.iterrows()):
            with cols[i % 2]:
                edit_btns = ""
                if can_edit():
                    edit_btns = '<div style="margin-top:10px;font-size:12px;color:#9fb0c9">✏️ Use Add Decision form to log updates</div>'
                st.markdown(f"""
                <div class="card-panel">
                    <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:10px">
                        <div>
                            <div style="font-size:11px;color:#9fb0c9">{row["date"]}</div>
                            <div style="font-weight:600;font-size:15px;color:#fff;margin-top:6px;line-height:1.4">{row["question"]}</div>
                        </div>
                        {badge(row["status"])}
                    </div>
                    <div style="font-size:12px;color:#9fb0c9;margin-top:6px">{row["entity"]} · {row["regime"]}</div>
                    <div style="font-size:13px;margin-top:8px;color:#dce6f4"><strong>Owner:</strong> {row["owner"]}</div>
                    <div style="font-size:13px;color:#dce6f4"><strong>Outcome:</strong> {row["outcome"]}</div>
                    <div style="font-size:13px;color:#9fb0c9;margin-top:6px;line-height:1.6">{row["rationale"]}</div>
                    {edit_btns}
                </div>""", unsafe_allow_html=True)

    st.markdown("---")

    if can_edit():
        with st.expander("➕ Log New Decision"):
            with st.form("add_decision"):
                f1,f2 = st.columns(2)
                entity   = f1.selectbox("Entity", st.session_state.entities_df["name"].tolist())
                regime   = f2.selectbox("Regime", st.session_state.regimes)
                f3,f4 = st.columns(2)
                owner    = f3.text_input("Owner", value=st.session_state.user_name)
                date_val = f4.text_input("Date (YYYY-MM-DD)", value=pd.Timestamp.today().strftime("%Y-%m-%d"))
                question  = st.text_area("Decision Question", height=70)
                rationale = st.text_area("Rationale", height=70)
                if st.form_submit_button("Log Decision"):
                    if entity and regime and question:
                        new_row = pd.DataFrame([{
                            "id": int(pd.Timestamp.now().timestamp()),
                            "date": date_val, "entity": entity, "regime": regime,
                            "question": question, "outcome": "Open",
                            "owner": owner or current_role(),
                            "rationale": rationale, "status": "Open"
                        }])
                        st.session_state.decisions_df = pd.concat([new_row, st.session_state.decisions_df], ignore_index=True)
                        st.success("✅ Decision logged.")
                        st.rerun()

    export_btn(st.session_state.decisions_df, "decision_log")
