# Healthcare Patient Risk Model

My Tutedude data analytics course project (completed November 2026). I worked with patient, diagnosis, lab and outcome data (200 patients) and built a model to flag high-risk patients.

## What I did
- SQL (Healthcares.sql): joined patients, diagnoses, labs and outcomes; found abnormal lab results (blood sugar, cholesterol, haemoglobin), average lab results by diagnosis, and treatment cost by diagnosis
- Python: merged the tables with pandas, calculated length of stay, counted abnormal labs per patient, and trained a Random Forest classifier (age, length of stay, treatment cost) to predict complicated/deceased outcomes
- Checked the model with a ROC curve and built a small Streamlit app where you enter age, length of stay and treatment cost to get a risk prediction with probability
- Final sorted patient list with risk score saved in Sorted Patients.csv

## Tools used
SQL · Python (pandas, scikit-learn, matplotlib, Streamlit) · Excel

Note: This is course practice data, not real patient data.
