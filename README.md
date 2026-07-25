# Setup & Installation Guide

Follow these steps to set up and run the project environment:

## Setup Instructions

### 1. Clone the Repository
```bash
git clone github.com/anonhossain/devika
cd devika
```

### 2. Prepare Virtual Environment

PowerShell
```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Requirements

```bash
pip install -r requirements.txt
```

### 4. Configure Host & IP
-- Check the IP address of your team's host machine.
-- Update the host/IP configuration settings in your environment or configuration file accordingly.

### 5. Run the Project

```bash
python main.py
```
