# 🪟 Virtual Environment Setup for Windows

## Quick Setup (Easiest Method)

### Option 1: Use the Automated Script

1. **Open the project folder**
2. **Double-click** on `setup_windows.bat`
3. **Wait** for it to complete
4. **Done!** Everything is set up automatically

---

## Manual Setup (Step-by-Step)

### Step 1: Open Command Prompt

**Method 1:**
- Press `Win + R`
- Type `cmd`
- Press Enter

**Method 2:**
- Open the project folder in File Explorer
- Type `cmd` in the address bar
- Press Enter

### Step 2: Verify Python Installation

```cmd
python --version
```

You should see something like: `Python 3.8.x` or higher

**If Python is not found:**
- Download from: https://www.python.org/downloads/
- During installation, check "Add Python to PATH"
- Restart Command Prompt

### Step 3: Create Virtual Environment

```cmd
python -m venv venv
```

**What this does:**
- Creates a folder named `venv`
- Contains isolated Python installation
- Takes about 30 seconds

**If you see an error:**
```cmd
py -m venv venv
```

### Step 4: Activate Virtual Environment

```cmd
venv\Scripts\activate
```

**You'll know it worked when you see:**
```
(venv) C:\your\path\ecommerce_recommendation_system>
```

The `(venv)` at the start means it's active!

### Step 5: Upgrade pip

```cmd
python -m pip install --upgrade pip
```

### Step 6: Install Dependencies

```cmd
pip install -r requirements.txt
```

**This installs:**
- pandas (data processing)
- numpy (numerical computing)
- scikit-learn (machine learning)
- scipy (scientific computing)
- matplotlib (plotting)
- seaborn (visualizations)
- Pillow (image handling)

**Installation takes 2-5 minutes** depending on your internet speed.

### Step 7: Verify Installation

```cmd
python -c "import pandas, numpy, sklearn; print('✓ All packages installed successfully!')"
```

If you see the success message, you're ready!

---

## 🎯 Running the Project

### Every time you want to work on the project:

1. **Open Command Prompt** in the project folder
2. **Activate virtual environment:**
   ```cmd
   venv\Scripts\activate
   ```
3. **Run the program:**
   ```cmd
   python gui_app.py
   ```

### To deactivate when done:

```cmd
deactivate
```

---

## 🎬 Complete Workflow

```cmd
# 1. Navigate to project folder
cd C:\path\to\ecommerce_recommendation_system

# 2. Activate virtual environment
venv\Scripts\activate

# 3. Generate data (first time only)
python data_generator.py

# 4. Run the GUI application
python gui_app.py

# Or run the demo
python demo.py

# Or run evaluation
python evaluation.py

# 5. When finished, deactivate
deactivate
```

---

## 🔧 Troubleshooting

### Problem: "python is not recognized"

**Solution:**
1. Add Python to PATH:
   - Search for "Environment Variables" in Windows
   - Edit "Path" variable
   - Add: `C:\Users\YourName\AppData\Local\Programs\Python\Python3X`
   - Add: `C:\Users\YourName\AppData\Local\Programs\Python\Python3X\Scripts`
2. Restart Command Prompt

**Or use:**
```cmd
py -m venv venv
py -m pip install -r requirements.txt
```

### Problem: "cannot be loaded because running scripts is disabled"

**Solution:**
Run PowerShell as Administrator:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then try again in Command Prompt.

### Problem: "Access is denied"

**Solution:**
Run Command Prompt as Administrator:
- Search for "cmd" in Start Menu
- Right-click → "Run as administrator"

### Problem: Installation fails with timeout

**Solution:**
```cmd
pip install --timeout=1000 -r requirements.txt
```

### Problem: "No module named 'tkinter'"

**Solution:**
Tkinter comes with Python. Reinstall Python and check "tcl/tk and IDLE" during installation.

---

## 📂 Understanding the venv Folder

After creating virtual environment, you'll see:

```
ecommerce_recommendation_system/
├── venv/                  ← Virtual environment folder
│   ├── Include/
│   ├── Lib/              ← Installed packages here
│   ├── Scripts/          ← Activation scripts
│   │   ├── activate.bat  ← Windows activation
│   │   ├── python.exe    ← Isolated Python
│   │   └── pip.exe       ← Isolated pip
│   └── pyvenv.cfg
├── data/
├── recommendation_engine.py
└── ...
```

**Important:** The `venv` folder is already in `.gitignore` - don't commit it to GitHub!

---

## ✅ Quick Check Commands

```cmd
# Check if virtual environment is active
where python
# Should show: ...\venv\Scripts\python.exe

# Check installed packages
pip list

# Check specific package
pip show pandas

# Check Python version
python --version
```

---

## 🎓 For Your Project Submission

### Before Recording Video or Viva:

```cmd
# 1. Activate venv
venv\Scripts\activate

# 2. Test everything works
python demo.py

# 3. Launch GUI
python gui_app.py
```

### For Fresh Setup on Another Computer:

Just need 3 files:
1. Project folder (entire thing)
2. Run: `setup_windows.bat`
3. Done!

---

## 💡 Pro Tips

### Tip 1: Create Desktop Shortcut

Create a file named `Run_Project.bat`:
```batch
@echo off
cd /d "C:\path\to\ecommerce_recommendation_system"
call venv\Scripts\activate.bat
python gui_app.py
pause
```

Double-click to run the project instantly!

### Tip 2: VS Code Integration

If using VS Code:
1. Open project folder
2. Press `Ctrl + Shift + P`
3. Type "Python: Select Interpreter"
4. Choose `venv\Scripts\python.exe`

VS Code will auto-activate venv in terminal!

### Tip 3: Quick Commands

Create `run.bat`:
```batch
@echo off
call venv\Scripts\activate.bat
python %*
```

Then use:
```cmd
run gui_app.py
run demo.py
run evaluation.py
```

---

## 🆘 Still Having Issues?

### Check Python Installation:

```cmd
python --version
pip --version
```

Both should work. If not, reinstall Python from python.org

### Completely Start Over:

```cmd
# 1. Delete venv folder
rmdir /s venv

# 2. Create fresh virtual environment
python -m venv venv

# 3. Activate
venv\Scripts\activate

# 4. Install dependencies
pip install -r requirements.txt
```

---

## 📺 Video Guide

**Creating Virtual Environment:**
1. Open cmd in project folder ✓
2. Run: `python -m venv venv` ✓
3. Activate: `venv\Scripts\activate` ✓
4. Install: `pip install -r requirements.txt` ✓
5. Run: `python gui_app.py` ✓

**You should see:**
- `(venv)` in command prompt
- Packages installing successfully
- GUI launching without errors

---

## ✨ Summary

```cmd
# One-time setup:
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# Every time you work:
venv\Scripts\activate
python gui_app.py

# When done:
deactivate
```

**That's it! You're ready to go! 🚀**

---

**Need Help?**
- Check Python is installed: `python --version`
- Make sure you're in project folder
- Run Command Prompt as Administrator if needed
- Use the automated script: `setup_windows.bat`

**Good luck with your project! 💪**
