#!/bin/bash
# setup_instructions.sh
# Reference commands for macOS & Linux users to set up a virtual environment.

echo "--- Step 1: Navigate to the project directory ---"
# cd /path/to/project (replace with actual path)

echo "--- Step 2: Create a virtual environment named 'venv' ---"
python3 -m venv venv

echo "--- Step 3: Activate the virtual environment ---"
source venv/bin/activate

echo "--- Step 4: Upgrade pip to the latest version ---"
pip install --upgrade pip

echo "--- Step 5: Verify Python and Pip paths (should point to 'venv' folder) ---"
which python
which pip

echo "--- Step 6: Install packages from requirements.txt ---"
pip install -r requirements.txt

echo "--- Step 7: View installed packages ---"
pip list

echo "--- Step 8: Deactivate when finished ---"
# deactivate
