# SnapSpend — AI-Powered Expense Tracker

This project demonstrates how **AI-powered receipt scanning** can automatically extract expense details such as merchant, amount, date, and category — converting messy receipts into clean, structured expense data.  
SnapSpend provides a mobile-friendly UI, a FastAPI backend, and a lightweight **BYOK (Bring Your Own Key)** browser version.

---

> 📝 **Note (Important)**
>
> The live demo below is a **Client-Side “Lite” version** using a **BYOK (Bring Your Own Key)** architecture so it can run safely in the browser and be hosted on GitHub Pages.
>
> The **Full-Stack Production Version (FastAPI backend)** — with real server processing — is included in this repository.

🌐 **Live Demo (Lite Version)**  
https://sourabh11001.github.io/SnapSpend/


## 🔍 Objective
To build a smart expense tracker that:

- Scans receipts using AI  
- Automatically extracts expense fields  
- Stores expenses locally (privacy-first)  
- Allows filtering, sorting, and PDF export  

while also offering a **single-file HTML version** that runs directly in the browser.

---

## 🧰 Tools & Technologies Used
- **Python**, **FastAPI** — backend + AI processing  
- **JavaScript**, **Tailwind CSS** — responsive UI  
- **LocalStorage** — secure local data storage  
- **jsPDF** — PDF export  
- **Gemini Vision API** — receipt extraction  
- **SQLite (optional)** — backend database support  

---

## 📊 Project Workflow
1️⃣ **Upload / Scan Receipt** — user selects an image  
2️⃣ **AI Processing** — receipt content extracted  
3️⃣ **Parsing** — merchant, total, date, category identified  
4️⃣ **Verify & Edit** — user confirms data  
5️⃣ **Store Locally** — expense saved on device  
6️⃣ **Manage Expenses** — filter, sort, delete, export as PDF  

---

## 🌐 Two Versions Included

### 1️⃣ Backend + Frontend (Developer Mode)
- FastAPI backend calls AI securely  
- Structured JSON responses  
- Easily extendable (auth, dashboards, cloud DB, etc.)

### 2️⃣ HTML-Only BYOK Version (GitHub Pages)
- Single standalone HTML file  
- User pastes their own API key  
- Runs fully in the browser (works offline after first load)  
- Perfect for demos & mobile use  

---

## 📈 Key Features
- 📷 AI receipt scanning  
- 💾 Local, private expense storage  
- 🔎 Category filters & sorting  
- 📄 PDF report export  
- ➕ Manual add mode  
- 🗑 Delete & manage transactions  

---

## 🚀 Run the Backend Version

Install dependencies:
```bash
pip install -r requirements.txt
```

Start server:
```bash
uvicorn main:app --reload
```

The frontend connects automatically to the `/scan` endpoint.  
If the server URL changes, update the fetch URL inside the HTML.

---

## 🌐 Use the HTML-Only (BYOK) Version

Open:

```
snapspend.html
```

Then:

1️⃣ Open **Settings**  
2️⃣ Paste your **Gemini API Key**  
3️⃣ Start scanning 🎉  

➡️ The key remains **only in your browser — never uploaded.**

—or deploy via GitHub Pages:

```
https://sourabh11001.github.io/SnapSpend/
```

---

## 📂 Repository Structure

```
📁 SnapSpend/
│
├── main.py              # FastAPI backend
├── database.py          # Database logic
├── models.py            # SQLAlchemy models
├── schemas.py           # API schemas
├── snapspend.html       # Standalone BYOK version
├── requirements.txt     # Dependencies
└── README.md
```

---

## ❓ Why Two Versions?

**BYOK HTML version** — simple, private, runs anywhere  
**Backend version** — secure, scalable, production-ready  

This demonstrates strong skills in:

- full-stack architecture  
- API design  
- AI integration  
- clean UI development  

---

## 💡 Future Improvements
- User authentication  
- Cloud database integration  
- Spending analytics dashboard  
- Monthly email reports  
- Budget alerts  

---

## 🙌 Contribution
Pull requests, feature ideas, and feedback are welcome!

---

## 📜 License
This project is open-source — feel free to explore, learn, and build on top of it.

---

⭐ **If you found this project helpful, please give it a star!**  
📂 **GitHub Repository:**  
https://github.com/sourabh11001/SnapSpend
