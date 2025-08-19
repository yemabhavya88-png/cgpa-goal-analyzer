# 📘 CGPA Goal Analyzer – README

## 1. Setup (Windows)
cd %USERPROFILE%\Documents
mkdir cgpa-goal-analyzer
cd cgpa-goal-analyzer
python -m venv venv
venv\Scripts\activate

## 2. Install required libraries
pip install streamlit pandas numpy matplotlib

## 3. Add the project files
Make sure you have these files inside `cgpa-goal-analyzer`:
- gpa_cli.py
- gpa_app.py
- README.txt
- (optional) requirements.txt  

If you don’t have them yet:
- Copy the script from ChatGPT → paste into Notepad → Save As → choose All Files → name it `gpa_cli.py` or `gpa_app.py`.

## 4. Run the CLI version
python gpa_cli.py --current_cgpa 3.1 --credits_done 60 --credits_left 30 --target_cgpa 3.5

This prints:
- required GPA for remaining credits
- possible A/B/C combinations

## 5. Run the Web App
streamlit run gpa_app.py

Open the link it shows (usually http://localhost:8501).  
You’ll see sliders for input and tables/graphs of your grade plans.

## 6. Example resume description
CGPA Goal Analyzer — Python, Streamlit, Pandas  
- Built an academic planning tool to calculate required GPA and possible grade distributions to achieve a target CGPA.  
- Implemented GPA math + combinatorial logic for A/B/C grade plans.  
- Delivered both a CLI and an interactive web app with data visualization.
