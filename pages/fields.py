"""Page: Instrument Field Explorer."""
import streamlit as st
from utils.helpers import badge, section_header, add_approval_item, export_btn
from utils.session import can_edit, current_role
import pandas as pd


def render():
    df = st.session_state.products_df.copy()
    g_entity = st.session_state.get("g_entity","All entities")
    g_regime = st.session_state.get("g_regime","All regimes")
    g_search = st.session_state.get("g_search","").lower()

    section_header("Instrument Field Explorer", "Product-level mapping of reporting fields by entity and regime.")

    # Filters
    if g_entity != "All entities": df = df[df["entity"] == g_entity]
    if g_regime != "All regimes":  df = df[df["regime"] == g_regime]
    if g_search:
        df = df[df.apply(lambda r: g_search in " ".join(str(v) for v in r.values).lower(), axis=1)]

    c1, c2, c3 = st.columns(3)
    c1.metric("Products Mapped", len(df))
    c2.metric("Regimes Covered", df["regime"].nunique())
    c3.metric("Under Review",    len(df[df["review_status"]=="Under Review"]))

    st.markdown("---")

    if df.empty:
        st.info("No field mappings match the current filters.")
    else:
        cols = st.columns(3)
        for i, (_, row) in enumerate(df.iterrows()):
            with cols[i % 3]:
                fields_list = [f.strip() for f in str(row["required_fields"]).split(",") if f.strip()]
                chips = "".join(f'<span style="background:#111f34;border:1px solid #21324d;padding:4px 9px;border-radius:999px;font-size:11px;margin:2px;display:inline-block">{f}</span>' for f in fields_list)
                edit_btn = f'<div style="margin-top:10px"><span style="font-size:12px;color:#9fb0c9">✏️ Edit available in Compliance Editor role</span></div>' if can_edit() else ""
                st.markdown(f"""
                <div class="card-panel">
                    <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:10px;margin-bottom:8px">
                        <div>
                            <div style="font-weight:600;font-size:16px;color:#fff">{row["product"]}</div>
                            <div style="font-size:12px;color:#9fb0c9;margin-top:3px">{row["entity"]}</div>
                        </div>
                        <div style="display:flex;flex-direction:column;gap:5px;align-items:flex-end">
                            {badge(row["rule"])}{badge(row["review_status"])}
                        </div>
                    </div>
                    <div style="font-size:12px;color:#9fb0c9;margin-bottom:8px">{row["regime"]}</div>
                    <div style="flex-wrap:wrap">{chips}</div>
                    <div style="font-size:12px;color:#9fb0c9;margin-top:10px;line-height:1.6">{row["rationale"]}</div>
                    {edit_btn}
                </div>""", unsafe_allow_html=True)

    st.markdown("---")

    if can_edit():
        with st.expander("➕ Add Field Mapping"):
            with st.form("add_field"):
                fc1, fc2 = st.columns(2)
                product = fc1.text_input("Product")
                entity  = fc2.selectbox("Entity", st.session_state.entities_df["name"].tolist())
                fc3, fc4 = st.columns(2)
                regime  = fc3.selectbox("Regime", st.session_state.regimes)
                rule    = fc4.selectbox("Rule", ["Applicable","Conditional"])
                fields_txt = st.text_area("Required Fields (comma separated)")
                rationale  = st.text_area("Rationale", height=70)
                if st.form_submit_button("Add & Submit for Approval"):
                    if product and entity and regime:
                        new_row = pd.DataFrame([{
                            "id": int(pd.Timestamp.now().timestamp()),
                            "product": product, "entity": entity, "regime": regime,
                            "rule": rule, "required_fields": fields_txt,
                            "rationale": rationale, "review_status": "Draft"
                        }])
                        st.session_state.products_df = pd.concat([new_row, st.session_state.products_df], ignore_index=True)
                        add_approval_item("Field Mapping Change", current_role(), entity, regime, f"New field mapping: {product}", "Medium")
                        st.success("✅ Added and submitted for approval.")
                        st.rerun()

    export_btn(st.session_state.products_df, "field_mappings")
