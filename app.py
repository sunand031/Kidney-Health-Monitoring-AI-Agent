import streamlit as st
import pandas as pd

st.set_page_config(page_title="Kidney Health Monitoring AI Agent", page_icon="🩺", layout="wide")

try:
    from agent.ai_agent import kidney_agent
    from agent.database import create_database, view_records
    create_database()
except Exception as e:
    st.error(f"Import Error: {e}")
    st.stop()

st.title("🩺 Kidney Health Monitoring AI Agent")
st.sidebar.header("Patient Information")
name = st.sidebar.text_input("Patient Name")
age = st.sidebar.number_input("Age",1,120,30)

st.header("Patient Medical Information")
features=[age]

for label in ["Blood Pressure","Specific Gravity","Albumin","Sugar"]:
    features.append(st.number_input(label))

features.append(1 if st.selectbox("Red Blood Cells",["Normal","Abnormal"])=="Normal" else 0)
features.append(1 if st.selectbox("Pus Cell",["Normal","Abnormal"])=="Normal" else 0)
features.append(1 if st.selectbox("Pus Cell Clumps",["Not Present","Present"])=="Present" else 0)
features.append(1 if st.selectbox("Bacteria",["Not Present","Present"])=="Present" else 0)

for label in ["Blood Glucose Random","Blood Urea","Serum Creatinine","Sodium","Potassium","Hemoglobin","Packed Cell Volume","White Blood Cell Count","Red Blood Cell Count"]:
    features.append(st.number_input(label))

features.append(1 if st.selectbox("Hypertension",["No","Yes"])=="Yes" else 0)
features.append(1 if st.selectbox("Diabetes Mellitus",["No","Yes"])=="Yes" else 0)
features.append(1 if st.selectbox("Coronary Artery Disease",["No","Yes"])=="Yes" else 0)
features.append(1 if st.selectbox("Appetite",["Good","Poor"])=="Good" else 0)
features.append(1 if st.selectbox("Pedal Edema",["No","Yes"])=="Yes" else 0)
features.append(1 if st.selectbox("Anemia",["No","Yes"])=="Yes" else 0)

if st.button("🔍 Predict Kidney Disease"):
    try:
        result=kidney_agent(name,age,features)
        st.success("Prediction Completed")
        st.write(result["prediction"])
        st.progress(int(result["confidence"]))
        st.write(f"{result['confidence']:.2f}%")
        st.info(result["recommendation"])
    except Exception as e:
        st.error(f"Prediction Error: {e}")

st.header("Patient History")
try:
    records=view_records()
    if records:
        df=pd.DataFrame(records,columns=["ID","Patient Name","Age","Prediction","Confidence","Recommendation"])
        st.dataframe(df,use_container_width=True)
    else:
        st.info("No patient records available.")
except Exception as e:
    st.error(f"Database Error: {e}")
