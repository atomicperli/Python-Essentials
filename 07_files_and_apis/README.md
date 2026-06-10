# Module 7: Files, JSON & Web APIs 🌐

This folder contains the teaching resources and reference scripts for **Module 7: Files, JSON & The requests Package**.

As a tutor, you can use these materials to teach reading/writing local files, manipulating JSON data, and calling REST APIs on the web using the third-party `requests` library.

---

## 📅 Folder Contents
*   [README.md](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/07_files_and_apis/README.md) — This teaching guide.
*   [1.file_handling.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/07_files_and_apis/1.file_handling.py) — Reading and writing plain text files using `with open(...)`.
*   [2.json_basics.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/07_files_and_apis/2.json_basics.py) — Parsing and formatting JSON data inside Python (using the `json` module).
*   [3.api_requests.py](file:///Users/yashwanthperli/Documents/Agentic-Developer/Python-Essentials/07_files_and_apis/3.api_requests.py) — Hands-on Practice: Interacting with the JSONPlaceholder REST API using `requests.get()`.

---

## 💡 Key Teaching Concepts

### 1. File Handling (`with open(...)`)
*   Explain that opening files manually requires closing them to avoid memory leaks. Python uses a context manager (`with`) to automatically close files when done.
*   **Modes:**
    *   `"r"`: Read mode (default)
    *   `"w"`: Write mode (overwrites everything!)
    *   `"a"`: Append mode (adds text to the end of the file)
*   **Key Functions:** `.read()`, `.write()`, `.readlines()`.

### 2. JSON Basics (`import json`)
*   JSON (JavaScript Object Notation) is the standard format for exchanging web data.
*   It looks almost identical to a Python dictionary!
*   **Serialization (Python Dict -> JSON String):** `json.dumps(dict)` or `json.dump(dict, file)` for writing to files.
*   **Deserialization (JSON String -> Python Dict):** `json.loads(string)` or `json.load(file)` for reading files.

### 3. Making HTTP Requests (`requests`)
*   Explain how the Internet works: Clients make **Requests** and Servers send **Responses**.
*   **HTTP Methods:** `GET` (fetch data) and `POST` (send data).
*   Use the `requests` library (must be installed via `pip install requests` first!).
*   **Concepts to cover:**
    *   `response.status_code` (e.g. `200` is OK, `404` is Not Found).
    *   `response.json()` (converts the response body directly into a Python list/dict).
    *   Using `try-except` blocks to handle network failure exceptions (`requests.exceptions.RequestException`).
