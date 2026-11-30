# SchemeSaarthi AI 🇮🇳

**An AI-powered government scheme discovery platform for Indian entrepreneurs.**

SchemeSaarthi AI aims to help entrepreneurs discover relevant Central and State Government schemes through personalized profiles, eligibility-based matching, and reliable official information.

## 🚀 Project Overview

Finding suitable government schemes can be difficult because information is spread across multiple government websites.

SchemeSaarthi AI aims to simplify this process by bringing scheme information into one platform and helping entrepreneurs identify schemes relevant to their business profiles.

## ✨ Key Features

- **Entrepreneur Profile:** Collects details such as age, location, business category, and business stage.
- **Dashboard:** Displays saved entrepreneur profile information.
- **Scheme Management:** Provides an initial admin interface to add and manage government scheme information.
- **Scheme Verification:** Supports verification statuses such as Verified, Needs Review, and Inactive.
- **Official Sources:** Designed to provide links to official government scheme information and application portals.
- **Personalized Matching:** Planned eligibility-based scheme recommendations.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| SQLite | Database |
| HTML5 | Page structure |
| CSS3 | Styling and UI |
| JavaScript | Frontend interactions |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
SchemeSaarthi-AI/
│
├── admin/
│   ├── __init__.py
│   └── scheme_manager.py
│
├── database/
│   └── db.py
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── templates/
│   ├── index.html
│   ├── profile.html
│   ├── dashboard.html
│   └── admin.html
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/techcracker-art/schemesaarthi-ai.git
```

### 2. Navigate to the project folder

```bash
cd schemesaarthi-ai
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open in your browser

```text
http://127.0.0.1:5000/
```

## 🗺️ Development Roadmap

- [x] Flask application setup
- [x] Homepage and navigation
- [x] Entrepreneur profile system
- [x] SQLite database integration
- [x] Entrepreneur dashboard
- [x] Initial admin scheme management interface
- [ ] Complete government scheme database
- [ ] Eligibility-based
