# Module 6: Package Management & Virtual Environments 📦

This folder contains the teaching resources and commands for **Module 6: Package Management & Virtual Environments**.

As a tutor, you can use these materials to teach the concept of dependency isolation and help students build, activate, and manage python packages using `venv` and `pip`.

---

## 📅 Folder Contents
*   [README.md](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/06_virtual_environments/README.md) — This teaching guide.
*   [setup_instructions.sh](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/06_virtual_environments/setup_instructions.sh) — Shell commands reference for macOS/Linux.
*   [setup_instructions.bat](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/06_virtual_environments/setup_instructions.bat) — Command Prompt commands reference for Windows.
*   [requirements.txt](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/06_virtual_environments/requirements.txt) — Example dependency file.

---

## 💡 Key Teaching Concepts

### 1. Why Virtual Environments?
*   Explain the **"Global Pollution"** problem: Installing packages globally on your machine can lead to version conflicts (e.g., Project A needs `requests v2.20` but Project B needs `requests v2.31`).
*   A **Virtual Environment** is a self-contained folder that contains its own Python installation and its own set of installed packages. It acts as an isolated sandbox for your project.

### 2. Creating a Virtual Environment
To create a virtual environment, we use Python's built-in module `venv`.
*   **Command:** `python -m venv <env_name>`
*   By convention, developers name the folder `venv` or `.venv`.
*   Explain that this creates a folder containing Python executables and a `site-packages` directory.

### 3. Activating the Environment
Before installing packages, the environment **must be activated**. This redirects the `python` and `pip` commands to the virtual environment folder.

| Operating System | Shell | Command |
| :--- | :--- | :--- |
| **macOS / Linux** | Terminal (bash/zsh) | `source venv/bin/activate` |
| **Windows** | Command Prompt (cmd) | `venv\Scripts\activate.bat` |
| **Windows** | PowerShell | `venv\Scripts\Activate.ps1` |

*How to know it is active:* The terminal prompt will be prefixed with the environment name, e.g., `(venv) computer:project$`.

### 4. Installing Packages with `pip`
*   `pip` is Python's package installer. It fetches libraries from the [Python Package Index (PyPI)](https://pypi.org/).
*   **Install a package:** `pip install <package_name>`
*   **Uninstall a package:** `pip uninstall <package_name>`
*   **List installed packages:** `pip list`

### 5. Dependency Management (`requirements.txt`)
*   **Export dependencies:** `pip freeze > requirements.txt` (saves a list of all installed packages and versions to a file).
*   **Install from file:** `pip install -r requirements.txt` (reads the file and installs all packages listed).
*   Explain that this is how developers share projects without sharing the heavy `venv/` folder (which should always be added to `.gitignore`!).

### 6. Deactivating the Environment
*   To stop using the environment and return to the system Python, simply run:
    ```bash
    deactivate
    ```
