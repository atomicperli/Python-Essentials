@echo off
REM setup_instructions.bat
REM Reference commands for Windows Command Prompt to set up a virtual environment.

echo --- Step 1: Navigate to the project directory ---
REM cd C:\path\to\project (replace with actual path)

echo --- Step 2: Create a virtual environment named 'venv' ---
python -m venv venv

echo --- Step 3: Activate the virtual environment ---
call venv\Scripts\activate.bat

echo --- Step 4: Upgrade pip to the latest version ---
python -m pip install --upgrade pip

echo --- Step 5: Verify Python path (should point to 'venv' folder) ---
where python

echo --- Step 6: Install packages from requirements.txt ---
pip install -r requirements.txt

echo --- Step 7: View installed packages ---
pip list

echo --- Step 8: Deactivate when finished ---
REM deactivate
