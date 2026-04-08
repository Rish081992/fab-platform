"""Page: Entity Heatmap — clickable cells → Applicability Detail."""
import streamlit as st
import pandas as pd
from utils.helpers import badge, section_header, add_approval_item
from utils.session import can_edit, current_role


def render():
    df_e = st.session_state.entities_df
    hm   = st.session_state.heatmap
    regs = st.session_state.regimes
    g_entity = st.session_state.get("g_entity", "All entities")
    g_regime = st.session_state.get("g_regime", "All regimes")
    g_search = st.session_state.get("g_search", "").lower()

    # ── Check if a detail is selected ────────────────────────
    if st.session_state.get("selected_detail"):
        _render_detail()
        return

    section_header(
        "Entity Heatmap",
        "Click any cell to open the applicability detail record.",
    )

    if can_edit():
        st.markdown('<div class="warn-box">✏️ You are in edit mode. Use Propose Change inside a detail record to submit changes for approval.</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="info-box">👁️ Read-only view. Switch to Compliance Editor or above to make changes.</div>', unsafe_allow_html=True)

    # Filter entities
    filtered = df_e.copy()
    if g_entity != "All entities":
        filtered = filtered[filtered["name"] == g_entity]
    if g_search:
        filtered = filtered[filtered.apply(lambda r: g_search in " ".join(str(v) for v in r.values).lower(), axis=1)]

    # Filter regimes
    show_regimes = regs if g_regime == "All regimes" else [g_regime]

    # Build clickable heatmap
    heads = "".join(f'<th style="text-align:center;min-width:110px">{r}</th>' for r in show_regimes)
    rows_html = ""
    for _, ent in filtered.iterrows():
        cells = ""
        for r in show_regimes:
            status = hm[ent["id"]][r]
            # Encode click info into button key
            btn_key = f"hm_{ent['id']}_{r}"
            cells += f'<td style="text-align:center" id="{btn_key}">{badge(status)}</td>'
        rows_html += f"""
        <tr>
          <td><div class="entity-name">{ent["name"]}</div><div class="entity-sub">{ent["location"]}</div></td>
          <td><span style="font-size:12px;color:#9fb0c9">{ent["type"]}</span></td>
          <td><span style="font-size:12px;color:#9fb0c9;font-family:monospace">{ent["regulator"]}</span></td>
          {cells}
        </tr>"""

    st.markdown(f"""
    <div class="heatmap-wrap" style="background:rgba(8,18,31,.78);border:1px solid #21324d;border-radius:14px;overflow:hidden">
    <table class="htable">
      <thead><tr>
        <th style="text-align:left;min-width:220px">Entity</th>
        <th style="text-align:left">Type</th>
        <th style="text-align:left">Regulator</th>
        {heads}
      </tr></thead>
      <tbody>{rows_html}</tbody>
    </table></div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("**Open a detail record** — select an entity and regime below:")

    col1, col2, col3 = st.columns([2, 2, 1])
    with col1:
        det_entity = st.selectbox("Entity", df_e["name"].tolist(), key="det_entity_sel")
    with col2:
        det_regime = st.selectbox("Regime", regs, key="det_regime_sel")
    with col3:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Open Detail →", use_container_width=True):
            ent_row = df_e[df_e["name"] == det_entity].iloc[0]
            status  = hm[ent_row["id"]][det_regime]
            st.session_state.selected_detail = {
                "entity":      det_entity,
                "jurisdiction": ent_row["jurisdiction"],
                "regulator":   ent_row["regulator"],
                "regime":      det_regime,
                "status":      status,
                "rationale":   (
                    "This entity is directly mapped in-scope for the selected regime based on booking footprint and local regulatory perimeter."
                    if status == "Applicable" else
                    "Applicability depends on booking model, counterparty location, product type, or execution facts."
                    if status == "Conditional" else
                    "No direct applicability is currently mapped for this entity-regime pair."
                ),
                "trigger_conditions": (
                    "Cross-border activity, delegated reporting structure, execution venue, or product scope may trigger obligations."
                    if status == "Conditional" else "No additional trigger conditions recorded."
                ),
                "owner":           "Compliance Governance",
                "reviewer":        "Regulatory Reporting Lead",
                "review_date":     "2026-02-25",
                "next_review":     "2026-06-30",
                "source":          "Internal legal-entity inventory and regime applicability note.",
                "approval_status": "Approved" if status == "Not Applicable" else "Under Review",
                "linked_exemptions": "Relevant exemptions linked where applicable" if status == "Applicable" else "None linked",
                "linked_decision":  "Decision log available for interpretation history",
            }
            st.rerun()

    # Legend
    st.markdown("""
    <div style="display:flex;gap:20px;margin-top:16px;flex-wrap:wrap">
        <div style="display:flex;align-items:center;gap:8px;font-size:12px;color:#9fb0c9">
            <span class="badge-applicable">Applicable</span> Direct obligation
        </div>
        <div style="display:flex;align-items:center;gap:8px;font-size:12px;color:#9fb0c9">
            <span class="badge-conditional">Conditional</span> Counterparty / cross-border dependent
        </div>
        <div style="display:flex;align-items:center;gap:8px;font-size:12px;color:#9fb0c9">
            <span class="badge-na">–</span> Not applicable
        </div>
    </div>
    """, unsafe_allow_html=True)


def _render_detail():
    d = st.session_state.selected_detail
    editable = can_edit()

    col_back, _ = st.columns([1, 5])
    with col_back:
        if st.button("← Back to Heatmap"):
            st.session_state.selected_detail = None
            st.rerun()

    section_header(
        "Applicability Detail",
        "The governable record behind a heatmap cell — compliance interprets, documents, and submits material changes here."
    )

    # 8 KV cards
    fields = [
        ("Entity",      d["entity"]),
        ("Jurisdiction", d["jurisdiction"]),
        ("Regulator",   d["regulator"]),
        ("Regime",      d["regime"]),
        ("Owner",       d["owner"]),
        ("Reviewer",    d["reviewer"]),
        ("Last Review", d["review_date"]),
        ("Next Review", d["next_review"]),
    ]
    cols = st.columns(4)
    for i, (k, v) in enumerate(fields):
        with cols[i % 4]:
            st.markdown(f"""
            <div class="card-panel">
                <div class="kv-label">{k}</div>
                <div class="kv-value">{v}</div>
            </div>""", unsafe_allow_html=True)

    col_main, col_gov = st.columns([2, 1])

    with col_main:
        st.markdown(f"""
        <div class="card-panel">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:12px">
                <h4>Current Status</h4>{badge(d["status"])}
            </div>
        </div>""", unsafe_allow_html=True)

        if editable:
            rationale = st.text_area("Rationale", value=d["rationale"], height=100, key="det_rationale")
            trigger   = st.text_area("Trigger Conditions", value=d["trigger_conditions"], height=80, key="det_trigger")
            source    = st.text_input("Source Reference", value=d["source"], key="det_source")

            col_a, col_b = st.columns(2)
            with col_a:
                if st.button("Save Draft"):
                    st.session_state.selected_detail["rationale"]          = rationale
                    st.session_state.selected_detail["trigger_conditions"] = trigger
                    st.session_state.selected_detail["source"]             = source
                    st.success("Draft saved.")
            with col_b:
                if st.button("Submit for Approval →"):
                    add_approval_item(
                        "Applicability Change",
                        current_role(),
                        d["entity"], d["regime"],
                        f"Updated rationale / trigger conditions for {d['entity']} — {d['regime']}.",
                        "High"
                    )
                    st.success("✅ Submitted for approval. Check Pending Approvals.")
                    st.session_state.selected_detail = None
                    st.rerun()
        else:
            st.markdown(f"""
            <div class="card-panel">
                <div class="kv-label">Rationale</div>
                <div class="kv-value">{d["rationale"]}</div>
                <div class="kv-label">Trigger Conditions</div>
                <div class="kv-value">{d["trigger_conditions"]}</div>
                <div class="kv-label">Source Reference</div>
                <div class="kv-value">{d["source"]}</div>
            </div>""", unsafe_allow_html=True)

    with col_gov:
        st.markdown(f"""
        <div class="card-panel">
            <h4>Governance</h4>
            <div class="kv-label">Approval Status</div>
            <div style="margin-top:5px">{badge(d["approval_status"])}</div>
            <div class="kv-label">Linked Exemptions</div>
            <div class="kv-value">{d["linked_exemptions"]}</div>
            <div class="kv-label">Linked Decision</div>
            <div class="kv-value">{d["linked_decision"]}</div>
        </div>""", unsafe_allow_html=True)
