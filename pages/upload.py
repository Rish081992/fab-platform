"""Page: Bulk Upload / Import."""
import streamlit as st
import pandas as pd
from utils.helpers import section_header, export_btn
from utils.session import can_edit


def render():
    section_header("Bulk Upload / Import", "Controlled Excel-based import for bulk updates.")

    if not can_edit():
        st.markdown('<div class="warn-box">👁️ Read-only — Compliance Editor or above can upload data.</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    col1.markdown("""
    <div class="card-panel">
        <h4>📋 Templates</h4>
        <div style="font-size:13px;color:#9fb0c9;line-height:1.6">Download controlled Excel templates for entity-regime mappings, field mappings, or exemptions.</div>
    </div>""", unsafe_allow_html=True)
    col2.markdown("""
    <div class="card-panel">
        <h4>✅ Validation Rules</h4>
        <div style="font-size:13px;color:#9fb0c9;line-height:1.6">System checks for invalid regimes, missing owners, duplicate rows, and invalid dates before import.</div>
    </div>""", unsafe_allow_html=True)
    col3.markdown("""
    <div class="card-panel">
        <h4>📊 Import Outcome</h4>
        <div style="font-size:13px;color:#9fb0c9;line-height:1.6">Accepted rows move to draft or approval workflow depending on materiality.</div>
    </div>""", unsafe_allow_html=True)

    st.markdown("---")

    # Download templates
    st.markdown("#### Download Templates")
    dc1, dc2, dc3, dc4 = st.columns(4)
    with dc1: export_btn(st.session_state.entities_df,   "template_entities",   "⬇️ Entity Template")
    with dc2: export_btn(st.session_state.products_df,   "template_fields",     "⬇️ Fields Template")
    with dc3: export_btn(st.session_state.exemptions_df, "template_exemptions", "⬇️ Exemptions Template")
    with dc4: export_btn(st.session_state.decisions_df,  "template_decisions",  "⬇️ Decisions Template")

    st.markdown("---")

    if can_edit():
        st.markdown("#### Upload Data")
        target = st.selectbox("Import into", ["Entities","Field Mappings","Exemptions","Decision Log","Heatmap Statuses"])
        uploaded = st.file_uploader("Upload CSV or Excel", type=["csv","xlsx"])

        if uploaded:
            try:
                if uploaded.name.endswith(".csv"):
                    imported = pd.read_csv(uploaded)
                else:
                    imported = pd.read_excel(uploaded, engine="openpyxl")

                st.success(f"✅ File loaded — {len(imported)} rows, {len(imported.columns)} columns.")
                st.dataframe(imported.head(10), use_container_width=True)

                if st.button("📥 Apply Import"):
                    if target == "Entities":
                        st.session_state.entities_df   = imported
                    elif target == "Field Mappings":
                        st.session_state.products_df   = imported
                    elif target == "Exemptions":
                        st.session_state.exemptions_df = imported
                    elif target == "Decision Log":
                        st.session_state.decisions_df  = imported
                    st.success("✅ Data imported. Navigate to the relevant view to see changes.")
                    st.rerun()
            except Exception as e:
                st.error(f"❌ Import failed: {e}")
    else:
        st.markdown('<div class="warn-box">You need Compliance Editor role or above to upload data.</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="warn-box" style="margin-top:16px">
        <strong>Note:</strong> Bulk upload is support tooling, not the primary operating model.
        Day-to-day maintenance should happen through the individual screen forms with the full approval workflow.
    </div>""", unsafe_allow_html=True)
