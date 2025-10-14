# ============================================================
# Streamlit App: Extubation Early Death Risk Calculator
# ============================================================
import streamlit as st
import numpy as np

def predict_risk(age, gcs, vent_days, icp_monitor, dxgroup, mannitol, craniotomy, race, omeicu):
    intercept = 0.549600
    beta_icp = -0.237806
    beta_dx = {"IPH": 1.149933, "SAH": 1.785271, "TBI": 1.505715, "AIS": 0.0}
    beta_mannitol = 0.422082
    beta_craniotomy = -0.763025
    beta_race = -0.581994
    beta_age = -0.000500
    beta_gcs = -0.261350
    beta_vent = -0.036387
    beta_omeicu = 0.000008

    lp = (
        intercept
        + beta_icp * icp_monitor
        + beta_dx.get(dxgroup, 0)
        + beta_mannitol * mannitol
        + beta_craniotomy * craniotomy
        + beta_race * (1 if race == "White" else 0)
        + beta_age * age
        + beta_gcs * gcs
        + beta_vent * vent_days
        + beta_omeicu * omeicu
    )

    prob = 1 / (1 + np.exp(-lp))
    return round(prob, 3)


# --- Streamlit Interface ---
st.title("🧠 Extubation Early Death Risk Calculator")
st.write("Predicts risk of dying ≤120 minutes after extubation (Matched Model).")

age = st.number_input("Age (years)", 0, 120, 65)
gcs = st.slider("Lowest GCS (3–15)", 3, 15, 8)
vent_days = st.number_input("Ventilator Days", 0.0, 60.0, 4.0)
icp_monitor = st.radio("ICP Monitor Present?", ["No", "Yes"])
dxgroup = st.selectbox("Diagnosis Group", ["AIS", "IPH", "SAH", "TBI"])
mannitol = st.radio("Mannitol Used?", ["No", "Yes"])
craniotomy = st.radio("Craniotomy Performed?", ["No", "Yes"])
race = st.radio("Race Category", ["White", "NonWhite"])
omeicu = st.number_input("OMEICU Value", 0, 10000, 3000)

if st.button("Calculate Risk"):
    prob = predict_risk(
        age=age,
        gcs=gcs,
        vent_days=vent_days,
        icp_monitor=1 if icp_monitor == "Yes" else 0,
        dxgroup=dxgroup,
        mannitol=1 if mannitol == "Yes" else 0,
        craniotomy=1 if craniotomy == "Yes" else 0,
        race=race,
        omeicu=omeicu
    )
    st.success(f"Predicted probability of death ≤120 min: **{prob*100:.1f}%**")
