import streamlit as st

st.set_page_config(page_title="Surplus Compliance", layout="wide")
st.title("🛡️ E&S Surplus Lines Compliance")
st.markdown("**Instant 50-State Compliance Check** — Updated April 2026")

STATE_RULES = {
    "FL": {"decl": 0, "note": "No diligent effort required per HB 1549"},
    "LA": {"decl": 0, "note": "No diligent effort required"},
    "MS": {"decl": 0, "note": "No diligent effort required"},
    "VA": {"decl": 0, "note": "No diligent effort required"},
    "WI": {"decl": 0, "note": "No diligent effort required"},
    "DEFAULT": {"decl": 3, "note": "3 declinations required in most states"},
}

state = st.selectbox("Select Risk State", options=["AL","AK","AZ","AR","CA","CO","CT","DE","FL","GA","HI","ID","IL","IN","IA","KS","KY","LA","ME","MD","MA","MI","MN","MS","MO","MT","NE","NV","NH","NJ","NM","NY","NC","ND","OH","OK","OR","PA","RI","SC","SD","TN","TX","UT","VT","VA","WA","WV","WI","WY"], index=8)
is_ecp = st.checkbox("Is this an Exempt Commercial Purchaser (ECP)?", value=False)
decl_count = st.slider("Number of Declinations Received", 0, 10, 0)

if st.button("Check Compliance", type="primary"):
    if is_ecp:
        st.success("✅ COMPLIANT - ECP Exemption")
        st.info("No declinations needed under NRRA")
    elif state in :
        st.success("✅ COMPLIANT - No Declinations Required")
        st.info("**Required Disclosure:** Standard surplus lines disclosure required.")
        st.info(f"**Note:** {STATE_RULES  }")
    else:
        required = 3
        if decl_count >= required:
            st.success(f"✅ COMPLIANT ({decl_count}/{required} declinations)")
            st.info("**Required Disclosure:** Standard surplus lines disclosure required.")
        else:
            st.error(f"⏳ Need {required - decl_count} more declinations")
            st.info("**Note:** 3 declinations required in this state")

st.caption("Professional demo for MGAs & Wholesalers • April 2026")
