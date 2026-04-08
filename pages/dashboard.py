"""Page: Executive Dashboard — read-only management overview."""
import streamlit as st
from utils.helpers import badge, section_header
from utils.session import current_role


def render():
    df_e  = st.session_state.entities_df
    hm    = st.session_state.heatmap
    ex    = st.session_state.exemptions_df
    dec   = st.session_state.decisions_df
    appr  = st.session_state.approvals_df
    regs  = st.session_state.regimes

    # KPIs
    all_vals = [v for row in hm.values() for v in row.values()]
    app_count  = sum(1 for v in all_vals if v == "Applicable")
    cond_count = sum(1 for v in all_vals if v == "Conditional")
    expiring   = len(ex[ex["status"] == "Expiring"])
    open_dec   = len(dec[dec["status"] == "Open"])
    pending    = len(appr[appr["status"] == "Pending"])

    section_header("Executive Dashboard", "Read-only management view — open items, expiring exemptions, pending approvals.")

    c1,c2,c3,c4,c5,c6 = st.columns(6)
    c1.metric("Regimes",      len(regs))
    c2.metric("Entities",     len(df_e))
    c3.metric("Applicable",   app_count)
    c4.metric("Conditional",  cond_count)
    c5.metric("Expiring",     expiring,  delta="⚠️ Review needed" if expiring > 0 else None)
    c6.metric("Open Items",   open_dec + pending, delta="⚠️ Action required" if (open_dec+pending) > 0 else None)

    st.markdown("---")

    col_main, col_side = st.columns([2, 1])

    with col_main:
        # Heatmap snapshot (first 6 entities × 6 regimes)
        st.markdown("#### Heatmap Snapshot")
        st.markdown('<div style="color:#9fb0c9;font-size:13px;margin-bottom:10px">High-level regulatory applicability across major FAB entities</div>', unsafe_allow_html=True)

        snap_entities = df_e.head(6)
        snap_regimes  = regs[:6]

        rows_html = ""
        for _, ent in snap_entities.iterrows():
            cells = "".join(f'<td style="text-align:center">{badge(hm[ent["id"]][r])}</td>' for r in snap_regimes)
            rows_html += f'<tr><td><div class="entity-name">{ent["name"]}</div><div class="entity-sub">{ent["location"]}</div></td>{cells}</tr>'

        heads = "".join(f'<th style="text-align:center;min-width:90px">{r}</th>' for r in snap_regimes)
        st.markdown(f"""
        <div class="heatmap-wrap" style="background:rgba(8,18,31,.78);border:1px solid #21324d;border-radius:14px;overflow:hidden">
        <table class="htable">
          <thead><tr><th style="text-align:left;min-width:200px">Entity</th>{heads}</tr></thead>
          <tbody>{rows_html}</tbody>
        </table></div>""", unsafe_allow_html=True)

    with col_side:
        # Open decisions
        st.markdown("#### Open Items")
        open_items = dec[dec["status"] == "Open"]
        if open_items.empty:
            st.markdown('<div class="warn-box">No open decisions.</div>', unsafe_allow_html=True)
        else:
            for _, row in open_items.iterrows():
                st.markdown(f"""
                <div class="card-panel" style="margin-bottom:10px">
                    <div style="font-size:13px;color:#fff">{row["question"][:80]}...</div>
                    <div style="font-size:11px;color:#9fb0c9;margin-top:5px">{row["entity"]} · {row["regime"]}</div>
                </div>""", unsafe_allow_html=True)

        # Expiring exemptions
        st.markdown("#### Expiring Exemptions")
        expiring_ex = ex[ex["status"] == "Expiring"]
        if expiring_ex.empty:
            st.markdown('<div class="info-box">No expiring exemptions.</div>', unsafe_allow_html=True)
        else:
            for _, row in expiring_ex.iterrows():
                st.markdown(f"""
                <div class="card-panel" style="margin-bottom:10px;display:flex;justify-content:space-between;align-items:center;gap:10px">
                    <div>
                        <div style="font-size:13px;color:#fff">{row["exemption"]}</div>
                        <div style="font-size:11px;color:#9fb0c9;margin-top:4px">{row["entity"]}</div>
                    </div>
                    <div>{badge("Expiring")}<br><span style="font-size:11px;color:#9fb0c9">{row["expiry"]}</span></div>
                </div>""", unsafe_allow_html=True)

        # Pending approvals
        st.markdown("#### Pending Approvals")
        pend = appr[appr["status"] == "Pending"]
        if pend.empty:
            st.markdown('<div class="info-box">No pending approvals.</div>', unsafe_allow_html=True)
        else:
            for _, row in pend.iterrows():
                st.markdown(f"""
                <div class="card-panel" style="margin-bottom:10px">
                    <div style="font-size:13px;color:#fff">{row["summary"][:70]}...</div>
                    <div style="font-size:11px;color:#9fb0c9;margin-top:4px">{row["entity"]} · {badge(row["priority"])}</div>
                </div>""", unsafe_allow_html=True)
