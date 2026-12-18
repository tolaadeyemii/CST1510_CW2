<div align="center">

# Python GitHub Repos Explorer

**One-line description of what the app does and who it is for.**
A multi page Streamlit app for exploring, filtering, managing, and analysing repositories from the Python organisation on GitHub. It is built for coursework users who want account login, interactive data tables and charts, record editing, and an AI assistant to ask questions about the dataset.

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

[Demo Video](https://www.loom.com/share/77420986b3d8420fae18b93c8b6b5c63) 

<img src="dashboard.png" alt="Dashboard screenshot" width="800">

</div>

---

## About

Two or three sentences: the problem the app solves, who it is for, and the data set it uses (with its source).

This app helps users browse, filter, chart, and manage Python organisation repository data in one place instead of digging through raw exports manually. It is built for CST1510 coursework users who want account login, interactive data tables and charts, record editing, and an AI assistant to ask questions about the dataset. It uses GitHub repository data fetched and loaded into SQLite.

## Features

- **Secure login** – registration and sign-in with bcrypt-hashed passwords and session state checks
- **SQLite database** – full CRUD using parameterised queries and column validation
- **Data page** – filters, metrics and charts built with Streamlit
- **AI chat page** – ask questions about the data using the groq api
- **External data** – fetched via fetch_data.py and loaded into SQLite via 'load_data.py'

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.11 |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Data | pandas, requests |
| AI | Groq API |

## Getting Started

**Prerequisites:** Python 3.11+ and Git.

```bash
git clone https://github.com/your-username/your-repo.git
cd your-repo
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python fetch_data.py               # download the data
python load_data.py                # load it into the database
streamlit run main.py
```

### Configuration

API keys are stored in `.streamlit/secrets.toml`. **Never commit this file.**

```toml
API_KEY = "your-key-here"
```

## Usage

1. **Register** a new account and **log in**.
2. Open the **Data** page to explore, filter and chart the data.
3. Add, edit or delete records.
4. Open the **Chat AI** page to ask questions about the data.

<img src="loginpage.png" alt="Login page" width="400"> <img src="AskAi.png" alt="Chat AI page" width="400">

## Project Structure

```text
CST1510_CW2/
├── main.py                  # Streamlit entry point (login / home)
├── pages/
│   ├── 1_Data.py            #Data table,filters,sorting and CSV download
│   ├── 4_Ask_AI.py          # AI chat assistant (Groq API)
│   ├── Dashboard.py         # Metrics, grouping and charts
│   └── Manage.py            # Add, edit, and delete records (CRUD)
├── app_model/
│   ├── ai.py                # AI summary builder and Groq API helper
│   ├── db.py                # Database connection
│   ├── records.py           # CRUD functions for records
│   ├── schema.py            # Table definitions
│   ├── session.py           # Session state and login checks
│   └── users.py             # User registration and login
├── DATA/                    # Raw data and SQLite database file
├── fetch_data.py            # Downloads data from the GitHub API
├── load_data.py             # Cleans data and loads it into SQLite
├── requirements.txt         # Python dependencies
├── .gitignore               # Ignores local and secret files
├── AskAi.png                # Ask AI page screenshot
├── dashboard.png            # Dashboard screenshot
├── loginpage.png            # Login page screenshot
└── README.md                # Project documentation

```

## Security

- Passwords are hashed and salted with **bcrypt**; plain-text passwords are never stored.
- All SQL uses **parameterised queries** to prevent SQL injection.
- API keys are kept in `.streamlit/secrets.toml`, which is listed in `.gitignore`.
- Protected pages check `st.session_state` and redirect logged-out users to the login page.

## Deployment (optional)

To deploy on **Streamlit Community Cloud**:

1. Push the repository to GitHub.
2. Create a new app at [share.streamlit.io](https://share.streamlit.io) and select `main.py`.
3. Paste the contents of `secrets.toml` under *Settings → Secrets*.

*If you do not deploy, delete this section and the Live App link above.*

## Author

Name: Adetola Adeyemi · M01112337 · [GitHub](https://github.com/tolaadeyemii/CST1510_CW2.git)
Built for **CST1510**, Middlesex University.

## Acknowledgements

- **Data:** GitHub REST API — Python organisation repositories ("https://api.github.com/orgs/python/repos")
- **Libraries:** [requests](https://docs.python-requests.org/en/latest/index.html),  [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/)
- **Generative AI:** *state what you used it for, or "Not used"* 
Used Gemini to help understand errors, debug issues and occasionally check how to explain my code clearly. Everything was tested in my own project and I can explain all the code submitted.


