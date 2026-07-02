import streamlit as st
import pickle

# Load model
with open("internship_model.pkl", "rb") as file:
    model = pickle.load(file)

st.title("Internship Selection Prediction")

st.write("Enter Student Details")

cgpa = st.number_input("CGPA", min_value=0.0, max_value=10.0)

skills = st.number_input("Skills (1-10)", min_value=1, max_value=10)

projects = st.number_input("Projects Completed", min_value=0)

aptitude = st.number_input("Aptitude Score", min_value=0, max_value=100)

communication = st.number_input("Communication Skill (1-10)", min_value=1, max_value=10)

if st.button("Predict"):

    student = [[cgpa, skills, projects, aptitude, communication]]

    prediction = model.predict(student)

    if prediction[0] == 1:
        st.success("🎉 Internship Selected")
    else:
        st.error("❌ Internship Not Selected")