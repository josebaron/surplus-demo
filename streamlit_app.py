import streamlit as st

st.set_page_config(page_title="E&S Compliance", layout="wide")
st.title("🛡️ E&S Surplus Lines Compliance")
st.markdown("**Instant 50-State Compliance Check**")

st.sidebar.header("Quick Demo")
if st.sidebar.button("🌴 Florida - No Declinations"):
    st.session_state.state = "FL"
if st.sidebar.button("💼 ECP Example"):
    st.session_state.state = "NY"

state = st.selectbox("Risk State", ["FL","NY","TX","CA","IL","GA","NC","SC","LA","MS","VA","WI"] + list("ABCDEFGHIJKLMNOPQRSTUVWXYZ".replace("FNYTXCAGILNSCSCLMVW","")), index=0)
is_ecp = st.checkbox("Is this an Exempt Commercial Purchaser (ECP)?", value=False)
decl_count = st.slider("Number of Declinations Received", 0, 10, 0)

if st.button("Check Compliance", type="primary"):
    if state == "FL" or is_ecp:
        st.success("✅ COMPLIANT - Ready for Placement")
        if state == "FL":
            st.info("**Required Florida Disclosure:** Additionally, surplus lines insurers’ policy rates and forms are not approved by any Florida regulatory agency.")
            st.info("**Notes:** No diligent effort required per HB 1549")
        else:
            st.info("**Notes:** No declinations needed under NRRA for ECP")
    else:
        if decl_count >= 3:
            st.success(f"✅ COMPLIANT ({decl_count}/3 declinations)")
        else:
            st.error(f"⏳ Need {3 - decl_count} more declinations")

st.caption("Professional demo version - Built for MGAs & Wholesalers | April 2026")
