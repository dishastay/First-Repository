import streamlit as st
import pandas as pd

st.title("📚 Smart Study Planner")

# Inputs (no form, so data stays visible)
subjects_input = st.text_input("Enter subjects (comma separated)")
weak_input = st.text_input("Enter weak subjects (comma separated)")
total_hours = st.number_input("Enter study hours per day", min_value=0.5, step=0.5)

if st.button("Generate Plan"):

    subjects = [s.strip() for s in subjects_input.split(",") if s.strip()]
    weak = [w.strip().lower() for w in weak_input.split(",") if w.strip()]

    if not subjects:
        st.error("Please enter at least one subject")
    else:
        weights = {}

        for sub in subjects:
            if sub.lower() in weak:
                weights[sub] = 2
            else:
                weights[sub] = 1

        total_weight = sum(weights.values())
        total_minutes = int(total_hours * 60)

        data = []
        allocated = 0

        for i, sub in enumerate(subjects):
            if i == len(subjects) - 1:
                minutes = total_minutes - allocated
            else:
                minutes = int((weights[sub] / total_weight) * total_minutes)
                allocated += minutes

            if minutes <= 0:
                minutes = 1

            data.append({
                "Subject": sub,
                "Time":f"{minutes}min"
            })

        df = pd.DataFrame(data)

        st.subheader("📊 Daily Study Plan")
        st.table(df)

        st.info("This study plan will be followed daily until changes are needed.")

        # Download option
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download Plan",
            data=csv,
            file_name="study_plan.csv",
            mime="text/csv"
        )
