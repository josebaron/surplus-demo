import streamlit as st

st.set_page_config(page_title="Surplus Lines Demo", layout="wide")
st.title("🚀 Surplus Lines AI Brokerage Agent")
st.markdown("**50-State Compliance Demo**")

st.sidebar.header("Quick Examples")
if st.sidebar.button("Florida - No Declinations Needed"):
    st.session_state.state = "FL"
if st.sidebar.button("New York - ECP Example"):
    st.session_state.state = "NY"

state = st.selectbox("Risk State", ["AL","AK","AZ","AR","CA","CO","CT","DE","FL","GA","HI","ID","IL","IN","IA","KS","KY","LA","ME","MD","MA","MI","MN","MS","MO","MT","NE","NV","NH","NJ","NM","NY","NC","ND","OH","OK","OR","PA","RI","SC","SD","TN","TX","UT","VT","VA","WA","WV","WI","WY"], index=8)
is_ecp = st.checkbox("Exempt Commercial Purchaser (ECP)?", value=False)
decl_count = st.slider("Declinations Received", 0, 10, 0)

if st.button("Check Compliance", type="primary"):
    if state == "FL" or is_ecp:
        st.success("✅ COMPLIANT")
        if state == "FL":
            st.info("**Required Disclosure:** Additionally, surplus lines insurers’ policy rates and forms are not approved by any Florida regulatory agency.")
            st.info("**Notes:** No diligent effort required per HB 1549")
        else:
            st.info("No declinations needed under NRRA for ECP")
    else:
        if decl_count >= 3:
            st.success(f"✅ COMPLIANT ({decl_count}/3 declinations)")
        else:
            st.error(f"⏳ Need {3 - decl_count} more declinations")
            
st.caption("Simple demo version - April 2026")
