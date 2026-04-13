# 🔐 PhishGuard

> Phishing Awareness Simulation Platform built with FastAPI

---

## 🚀 Overview

PhishGuard is a cybersecurity tool designed to simulate phishing attacks in a controlled and ethical environment.

It helps identify user behavior, track interactions, and improve security awareness.

---

## ⚡ Features

- 📧 Email phishing simulation (Gmail SMTP)
- 🔗 Click tracking system
- 🔐 Fake login page simulation
- 📊 Credential capture (training purpose only)
- 🧠 Admin dashboard (user behavior analysis)
- 🌐 Public access using Ngrok    

---

## 🛠️ Tech Stack

- **Backend:** FastAPI  
- **Database:** SQLite  
- **Templating:** Jinja2  
- **Email Service:** FastAPI-Mail  
- **Tunneling:** Ngrok  

---

## ⚙️ Setup & Run

```bash
git clone https://github.com/akku2525/phishguard.git
cd phishguard
pip install -r requirements.txt
uvicorn app.main:app --reload

---

## ⚠️ Disclaimer

This tool is strictly for educational and authorized security testing only.
Do NOT use for illegal purposes.
