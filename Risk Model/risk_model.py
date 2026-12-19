import pandas as pd
import numpy as np
patients = pd.read_csv("patients.csv")
diagnoses = pd.read_csv("diagnoses.csv")
outcomes = pd.read_csv("outcomes.csv")
labs = pd.read_csv("labs.csv")
patients = patients.merge(diagnoses, on="DiagnosisID")
patients = patients.merge(outcomes, on="OutcomeID")
patients["AdmissionDate"] = pd.to_datetime(patients["AdmissionDate"], dayfirst=True)
patients["DischargeDate"] = pd.to_datetime(patients["DischargeDate"], dayfirst=True)
patients["Lengthofstay"] = (patients["DischargeDate"]-patients["AdmissionDate"]).dt.days
patients["OutcomeEmcoded"] = patients["OutcomeName"].map({"Recovered":0, "Complicated":1, "Deceased":1})
patients["HighRisk"] = np.where((patients["Age"]>65)|(patients["OutcomeName"].isin(["Complicated", "Deceased"])),1,0)
abenormal_condition = {
    "Blood Sugar": lambda x:x>120,
    "Cholestrol": lambda x:x>200,
    "Hemoglobin": lambda x:x<13
}
def count_abnormal_labs(patientid):
    patients_labs = labs[labs["PatientID"]==patientid]
    count = 0
    for test_name, condition in abenormal_condition.items():
        test_result = patients_labs[patients_labs["TestName"]==test_name]
        count+=test_result["Result"].apply(condition).sum()
    return count
patients["AbenormalLabCount"] = patients["PatientID"].apply(count_abnormal_labs)
features = patients[["Age", "Lengthofstay", "TreatmentCost"]]
target = patients["OutcomeEmcoded"]
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
x_train, x_test,y_train, y_test = train_test_split(features, target, test_size=0.3, random_state=42)
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)
model.fit(x_train, y_train)
from sklearn.metrics import classification_report, confusion_matrix
y_pred = model.predict(x_test)
import matplotlib.pyplot as plt
from sklearn.metrics import roc_curve, auc
y_prob = model.predict_proba(x_test)[:,1]
fpr, tpr, thresholds = roc_curve(y_test,y_prob)
roc_auc = auc(fpr, tpr)
plt.figure()
plt.plot(fpr, tpr, color = "blue", label=f"ROC Curve (area={roc_auc:.2f})")
plt.plot([0,1],[0,1], color = "grey", linestyle="--")
plt.xlabel("False Positive rate")
plt.ylabel("True Positive rate")
plt.title("Reciever Opertaing Characterictics")
plt.legend(loc ="lower right")
plt.show()
import joblib
joblib.dump(model, "Risk_Model.ipynb")
import streamlit as st
model = joblib.load("Risk_Model.ipynb")
st.title("Healthcare Risk Stratisfication App")
age = st.number_input("Age", min_value=0)
length_of_stay = st.number_input("Length of stay (days)", min_value=0)
treatment_cost = st.number_input("Treatment Cost", min_value=0.0)
if st.button("Predict"):
    input_data = pd.DataFrame([[age, length_of_stay, treatment_cost]], columns=["Age", "Lengthofstay", "TreatmentCost"])
    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]
    st.write(f"Risk Prediction:{"High Risk" if prediction ==1 else "Low Risk"}")
    st.write(f"Risk Probability: {round(probability*100,2)}%")
