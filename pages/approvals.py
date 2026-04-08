"""Page: Pending Approvals — maker-checker workflow."""
import streamlit as st
from utils.helpers import badge, section_header, export_btn
from utils.session import can_approve, is_admin


def render():
    df = st.session_state.approvals_df.copy()

    section_header(
        "Pending Approvals",
        "Maker-checker workflow for material changes — Approver and Admin roles can approve or reject."
    )

    if can_approve():
        st.markdown('<div class="info-box">✅ You have approve / reject authority for this role.</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="warn-box">👁️ Read-only — switch to Approver or Admin to take action.</div>', unsafe_allow_html=True)

    c1,c2,c3 = st.columns(3)
    c1.metric("Total Submissions", len(df))
    c2.metric("Pending",           len(df[df["status"]=="Pending"]))
    c3.metric("Resolved",          len(df[df["status"].isin(["Approved","Rejected"])]))

    st.markdown("---")

    # Priority filter
    prio_filter = st.selectbox("Filter by status", ["All","Pending","Approved","Rejected"], key="appr_filter")
    show = df if prio_filter == "All" else df[df["status"] == prio_filter]

    if show.empty:
        st.info("No items match the selected filter.")
    else:
        for _, row in show.iterrows():
            col_info, col_action = st.columns([4, 1])
            with col_info:
                st.markdown(f"""
                <div class="card-panel">
                    <div style="display:flex;justify-content:space-between;gap:10px;align-items:flex-start;flex-wrap:wrap">
                        <div style="flex:1">
                            <div style="font-size:11px;color:#9fb0c9;margin-bottom:4px">{row["submission_date"]} &nbsp;·&nbsp; {row["item_type"]}</div>
                            <div style="font-weight:600;color:#fff;font-size:14px">{row["summary"]}</div>
                            <div style="font-size:12px;color:#9fb0c9;margin-top:5px">{row["entity"]} &nbsp;·&nbsp; {row["regime"]} &nbsp;·&nbsp; Submitted by: <strong style="color:#dce6f4">{row["submitted_by"]}</strong></div>
                        </div>
                        <div style="display:flex;gap:6px;flex-direction:column;align-items:flex-end">
                            {badge(row["priority"])}{badge(row["status"])}
                        </div>
                    </div>
                </div>""", unsafe_allow_html=True)

            with col_action:
                if can_approve() and row["status"] == "Pending":
                    st.markdown("<br>", unsafe_allow_html=True)
                    idx = st.session_state.approvals_df[st.session_state.approvals_df["id"] == row["id"]].index
                    col_a, col_b = st.columns(2)
                    with col_a:
                        if st.button("✅", key=f"appr_{row['id']}", help="Approve"):
                            st.session_state.approvals_df.loc[idx, "status"] = "Approved"
                            st.success(f"Approved: {row['summary'][:40]}...")
                            st.rerun()
                    with col_b:
                        if st.button("❌", key=f"rej_{row['id']}", help="Reject"):
                            st.session_state.approvals_df.loc[idx, "status"] = "Rejected"
                            st.warning(f"Rejected: {row['summary'][:40]}...")
                            st.rerun()

    st.markdown("---")
    export_btn(st.session_state.approvals_df, "approvals_log")
