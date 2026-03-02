# Keylogger Setup and Execution Guide

This document explains how to install dependencies, run the program, and understand the working steps.

---

## Step 1 — Update System

```
sudo apt update
```

---

## Step 2 — Install Required Packages

```
sudo apt install python3-pip python3-venv -y
```

---

## Step 3 — Create Project Folder

```
mkdir ~/keylogger-project
cd ~/keylogger-project
```

---

## Step 4 — Create Virtual Environment

```
python3 -m venv venv
```

Activate environment:

```
source venv/bin/activate
```

---

## Step 5 — Install Python Dependency

```
pip install pynput
```

Verify installation:

```
pip list
```

---

## Step 6 — Create Python File

```
nano keylogger.py
```

Paste the keylogger Python code and save:

```
CTRL + O → Enter
CTRL + X
```

---

## Step 7 — Run the Keylogger

```
python keylogger.py
```

Program will start capturing keyboard input.

Press ESC to stop logging.

---

## Step 8 — View Logged Keystrokes

```
cat keystrokes.txt
```

---

## Working Principle

1. Python listens to keyboard events using `pynput`.
2. Every key press triggers an event handler.
3. Keys are converted into readable characters.
4. Data is appended into a local log file.
5. Sessions are recorded with timestamps.

---

## Development Roadmap

Step 1 → Capture keystrokes ✅
Step 2 → Extract readable input
Step 3 → Handle special keys
Step 4 → Logging system
Step 5 → Security awareness analysis
Step 6 → Internship-level improvements

---

## Security Awareness

This simulation demonstrates risks such as:

* Password exposure
* Privacy invasion
* Unauthorized monitoring

### Defensive Measures

* Avoid running unknown scripts
* Use antivirus monitoring
* Restrict system permissions
* Apply endpoint security controls

---

## Run Instructions (Daily Usage)

```
cd ~/keylogger-project
source venv/bin/activate
python keylogger.py
```

---

## Status

Project Completed — Educational Demonstration
