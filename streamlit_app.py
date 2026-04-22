import streamlit as st

st.set_page_config(page_title="Surplus Compliance", layout="wide")
st.title("🛡️ E&S Surplus Lines Compliance")
st.markdown("**Instant 50-State Compliance Check**")

st.sidebar.header("Quick Demo")
if st.sidebar.button("🌴 Florida - No Declinations"):
    st.session_state.state = "FL"
if st.sidebar.button("💼 ECP Example"):
    st.session_state.state = "NY"

state = st.selectbox("Select Risk State", ["FL","NY","TX","CA","IL","GA","NC","SC","LA","MS","VA","WI","AL","AK","AZ","AR","CO","CT","DE","HI","ID","IN","IA","KS","KY","ME","MD","MA","MI","MN","MO","MT","NE","NV","NH","NJ","NM","ND","OH","OK","OR","PA","RI","SD","TN","UT","VT","WA","WV","WY"], index=0)
is_ecp = st.checkbox("Is this an Exempt Commercial Purchaser (ECP)?", value=False)
decl_count = st.slider("Number of Declinations Received", 0, 10, 0)

if st.button("Check Compliance", type="primary"):
    if is_ecp:
        st.success("✅ COMPLIANT - ECP Exemption")
        st.info("No declinations needed under the Nonadmitted and Reinsurance Reform Act (NRRA)")
    elif state == "FL" or state in :
        st.success("✅ COMPLIANT - No Declinations Required")
        st.info("**Required Disclosure:** Standard surplus lines disclosure required.")
        st.info("**State Note:** No diligent effort required in this state")
    else:
        if decl_count >= 3:
            st.success(f"✅ COMPLIANT ({decl_count}/3 declinations)")
            st.info("**Required Disclosure:** Standard surplus lines disclosure required.")
        else:
            st.error(f"⏳ Need {3 - decl_count} more declinations")
            st.info("**State Note:** 3 declinations typically required")

st.caption("Professional demo for MGAs & Wholesalers • April 2026")
