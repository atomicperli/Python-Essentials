# Python Installation Guide 🛠️

This guide will walk you through installing Python on **macOS** and **Windows**, setting up Visual Studio Code, and verifying that everything is working.

---

## 🍎 macOS Installation

You can install Python on macOS using one of the following two methods:

### Method A: Official Installer (Easiest for Beginners)
1. Go to the [Python Downloads Page](https://www.python.org/downloads/macos/).
2. Click the download link for the latest stable Python 3 release (e.g., Python 3.12+).
3. Open the downloaded `.pkg` file and follow the onscreen setup wizard.
4. Once completed, a window containing the Python folder will pop up. Double-click the file named **`Install Certificates.command`** in that folder (this installs SSL certificates needed for making API requests later!).

### Method B: Homebrew (Recommended for Developers)
If you already use [Homebrew](https://brew.sh/), you can install Python easily via the terminal:
1. Open the **Terminal** application.
2. Run the command:
   ```bash
   brew install python
   ```

---

## 🪟 Windows Installation

Choose one of the two methods below to install Python on Windows:

### Method A: Microsoft Store (Easiest & Safest)
1. Open the **Microsoft Store** app on your PC.
2. Search for `Python` and choose the latest official Python package (e.g., **Python 3.12** by Python Software Foundation).
3. Click **Get** or **Install**.
   * *Note: This installation handles path configurations automatically and is very stable for basic scripts.*

### Method B: Official Installer (Customizable)
1. Go to the [Python Downloads Page](https://www.python.org/downloads/windows/).
2. Download the **Windows Installer (64-bit)** for the latest stable version.
3. Run the downloaded `.exe` installer.
4. > [!IMPORTANT]
   > On the first screen of the installer, you **MUST** check the box that says **"Add python.exe to PATH"** at the bottom. If you do not check this, the terminal will not recognize the `python` command!
5. Click **Install Now** and follow the prompts.

---

## 🔎 Verifying the Installation

After installing, verify that Python is accessible from your command line.

1. Open your Terminal (macOS) or Command Prompt/PowerShell (Windows).
2. Run the command matching your operating system:

### On macOS / Linux:
```bash
python3 --version
pip3 --version
```

### On Windows:
```cmd
python --version
pip --version
```
*(Alternatively, you can try `py --version` on Windows.)*

You should see output similar to:
```text
Python 3.12.3
pip 24.0
```

---

## 💻 Setting Up Your Code Editor (VS Code)

To write and run your Python scripts efficiently, we recommend Visual Studio Code:

1. Download and install [Visual Studio Code](https://code.visualstudio.com/).
2. Open VS Code.
3. Click on the **Extensions** icon on the left sidebar (looks like four blocks, or press `Cmd+Shift+X` on macOS / `Ctrl+Shift+X` on Windows).
4. Search for **Python** (published by Microsoft) and click **Install**.
5. Restart VS Code if prompted.

---

## ❓ Troubleshooting & FAQs

### "Command not found" or "is not recognized"
*   **On Windows:** This means Python was not added to your system's `PATH`. Re-run the installer, choose **Modify**, and make sure the **Add python.exe to PATH** option is selected.
*   **On macOS:** If `python` does not work, make sure to type `python3` (with the `3` at the end). macOS sometimes maps `python` to an outdated system tool.

### "SSL: CERTIFICATE_VERIFY_FAILED" (macOS only)
If your Python scripts fail when downloading packages or calling APIs due to SSL certificate issues:
1. Open your Applications folder in Finder.
2. Open the **Python 3.x** folder.
3. Double-click the file named **`Install Certificates.command`**.
