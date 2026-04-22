import streamlit as st

st.set_page_config(page_title="Surplus Compliance", layout="wide")
st.title("🛡️ E&S Surplus Lines Compliance")
st.markdown("**Instant 50-State Compliance Check** — Updated April 2026")

# Real 50-State Rules
STATE_RULES = {
    "AL": {"decl": 3, "note": "3 declinations required"},
    "AK": {"decl": 3, "note": "3 declinations required"},
    "AZ": {"decl": 3, "note": "3 declinations required"},
    "AR": {"decl": 3, "note": "3 declinations required"},
    "CA": {"decl": 3, "note": "3 declinations required"},
    "CO": {"decl": 3, "note": "3 declinations required"},
    "CT": {"decl": 3, "note": "3 declinations required"},
    "DE": {"decl": 3, "note": "3 declinations required"},
    "FL": {"decl": 0, "note": "No diligent effort required per HB 1549"},
    "GA": {"decl": 3, "note": "3 declinations required"},
    "HI": {"decl": 3, "note": "3 declinations required"},
    "ID": {"decl": 3, "note": "3 declinations required"},
    "IL": {"decl": 3, "note": "3 declinations required"},
    "IN": {"decl": 3, "note": "3 declinations required"},
    "IA": {"decl": 3, "note": "3 declinations required"},
    "KS": {"decl": 3, "note": "3 declinations required"},
    "KY": {"decl": 3, "note": "3 declinations required"},
    "LA": {"decl": 0, "note": "No diligent effort required"},
    "ME": {"decl": 3, "note": "3 declinations required"},
    "MD": {"decl": 3, "note": "3 declinations required"},
    "MA": {"decl": 3, "note": "3 declinations required"},
    "MI": {"decl": 3, "note": "3 declinations required"},
    "MN": {"decl": 3, "note": "3 declinations required"},
    "MS": {"decl": 0, "note": "No diligent effort required"},
    "MO": {"decl": 3, "note": "3 declinations required"},
    "MT": {"decl": 3, "note": "3 declinations required"},
    "NE": {"decl": 3, "note": "3 declinations required"},
    "NV": {"decl": 3, "note": "3 declinations required"},
    "NH": {"decl": 3, "note": "3 declinations required"},
    "NJ": {"decl": 3, "note": "3 declinations required"},
    "NM": {"decl": 3, "note": "3 declinations required"},
    "NY": {"decl": 3, "note": "3 declinations required"},
    "NC": {"decl": 3, "note": "3 declinations required"},
    "ND": {"decl": 3, "note": "3 declinations required"},
    "OH": {"decl": 3, "note": "3 declinations required"},
    "OK": {"decl": 3, "note": "3 declinations required"},
    "OR": {"decl": 3, "note": "3 declinations required"},
    "PA": {"decl": 3, "note": "3 declinations required"},
    "RI": {"decl": 3, "note": "3 declinations required"},
    "SC": {"decl": 3, "note": "3 declinations required"},
    "SD": {"decl": 3, "note": "3 declinations required"},
    "TN": {"decl": 3, "note": "3 declinations required"},
    "TX": {"decl": 3, "note": "3 declinations required"},
    "UT": {"decl": 3, "note": "3 declinations required"},
    "VT": {"decl": 3, "note": "3 declinations required"},
    "VA": {"decl": 0, "note": "No diligent effort required"},
    "WA": {"decl": 3, "note": "3 declinations required"},
    "WV": {"decl": 3, "note": "3 declinations required"},
    "WI": {"decl": 0, "note": "No diligent effort required"},
    "WY": {"decl": 3, "note": "3 declinations required"},
}

st.sidebar.header("Quick Demo")
if st.sidebar.button("🌴 Florida - No Declinations"):
    st.session_state.state = "FL"
if st.sidebar.button("💼 ECP Example"):
    st.session_state.state = "NY"

state = st.selectbox("Select Risk State", options=sorted(STATE_RULES.keys()), index=8)
is_ecp = st.checkbox("Is this an Exempt Commercial Purchaser (ECP)?", value=False)
decl_count = st.slider("Number of Declinations Received", 0, 10, 0)

if st.button("Check Compliance", type="primary"):
    if is_ecp:
        st.success("✅ COMPLIANT - ECP Exemption")
        st.info("No declinations needed under the Nonadmitted and Reinsurance Reform Act (NRRA)")
    elif STATE_RULES  == 0:
        st.success("✅ COMPLIANT - No Declinations Required")
        st.info(f"**Required Disclosure:** Standard surplus lines disclosure required.")
        st.info(f"**State Note:** {STATE_RULES  }")
    else:
        required = STATE_RULES  if decl_count >= required:
            st.success(f"✅ COMPLIANT ({decl_count}/{required} declinations)")
            st.info("**Required Disclosure:** Standard surplus lines disclosure required.")
        else:
            st.error(f"⏳ Need {required - decl_count} more declinations")
            st.info(f"**State Note:** {STATE_RULES ['note']}")

st.caption("Professional demo for MGAs & Wholesalers • All 50 states updated April 2026")
