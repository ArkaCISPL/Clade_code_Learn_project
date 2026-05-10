# Project Execution Guide

This guide provides step-by-step instructions on how to set up and run the Expense Tracker project using Bash commands.

## Prerequisites
- Python 3.x installed on your system.
- Git installed.

## Step-by-Step Setup and Execution

### 1. Clone the Repository
If you haven't already cloned the project:
```bash
git clone https://github.com/ArkaCISPL/Clade_code_Learn_project.git
cd Clade_code_Learn_project
```

### 2. Create a Virtual Environment
It is recommended to use a virtual environment to keep dependencies isolated.
```bash
python -m venv venv
```

### 3. Activate the Virtual Environment
Depending on your operating system and shell, use the appropriate command:

**Windows (Git Bash / Bash):**
```bash
source venv/Scripts/activate
```

**Windows (CMD):**
```cmd
venv\Scripts\activate.bat
```

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies
Once the virtual environment is activated, install the required Python packages:
```bash
pip install -r requirements.txt
```

### 5. Run the Application
Start the Flask development server:
```bash
python app.py
```

### 6. Access the Application
Open your web browser and go to:
👉 **http://localhost:5001**

---

## Summary of Common Commands (Quick Reference)

| Action | Command |
| :--- | :--- |
| Activate Venv (Windows Bash) | `source venv/Scripts/activate` |
| Install Deps | `pip install -r requirements.txt` |
| Run Server | `python app.py` |
| Run Tests | `pytest` |
| Stop Server | `Ctrl + C` |
| Deactivate Venv | `deactivate` |
