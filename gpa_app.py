# gpa_app.py
import streamlit as st
import matplotlib.pyplot as plt

def calculate_required_gpa(current_cgpa, credits_done, credits_left, target_cgpa):
    total_credits = credits_done + credits_left
    required_total_points = target_cgpa * total_credits
    current_points = current_cgpa * credits_done
    needed_points = required_total_points - current_points
    required_gpa = needed_points / credits_left
    return required_gpa

st.title("🎓 CGPA Goal Analyzer")

# Inputs
current_cgpa = st.number_input("Current CGPA", min_value=0.0, max_value=4.0, step=0.01)
credits_done = st.number_input("Completed Credits", min_value=0, step=1)
credits_left = st.number_input("Remaining Credits", min_value=1, step=1)
target_cgpa = st.number_input("Target CGPA", min_value=0.0, max_value=4.0, step=0.01)

if st.button("Analyze"):
    required_gpa = calculate_required_gpa(current_cgpa, credits_done, credits_left, target_cgpa)

    st.subheader("📊 Results")
    st.write(f"Current CGPA: **{current_cgpa:.2f}**")
    st.write(f"Completed Credits: **{credits_done}**")
    st.write(f"Remaining Credits: **{credits_left}**")
    st.write(f"Target CGPA: **{target_cgpa:.2f}**")
    
    if required_gpa > 4.0:
        st.error(f"⚠️ It’s not mathematically possible to reach {target_cgpa:.2f}.")
    else:
        st.success(f"➡ You need to average at least **{required_gpa:.2f} GPA** in your remaining {credits_left} credits to reach your goal.")

        # Plot bar chart
        grades = ['Current CGPA', 'Required GPA']
        values = [current_cgpa, required_gpa]
        colors = ['skyblue', 'lightgreen']

        fig, ax = plt.subplots()
        ax.bar(grades, values, color=colors)
        ax.set_ylim(0, 4.0)
        ax.set_ylabel("GPA")
        ax.set_title("Current vs Required GPA")

        for i, v in enumerate(values):
            ax.text(i, v + 0.05, f"{v:.2f}", ha='center', fontweight='bold')

        st.pyplot(fig)
