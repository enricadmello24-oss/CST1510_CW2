<div align="center">

# Earthquake Data Explorer

**Earthquake Data Explorer is a web application built using Python and Streamlit. It allows users to view, search and manage earthquake records, explore data through charts and ask questions about the dataset using an AI assistant.**

</div>

---

## About

The application uses earthquake data collected through an API. The data is stored in an SQLite database so users can explore and manage the records.

## Features

- Login and Registration: Users can create an account and log in securely.
- Data: View, search and sort earthquake records.
- Dashboard: Explore earthquake statistics and charts.
- Manage: Add, edit and delete earthquake records.
- Ask AI: Ask questions about the earthquake dataset using the Groq API.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | User interface |
| SQLite | Database |
| Pandas | Data handling |
| bcrypt | Password hashing |
| Groq API | Provides the AI assistant |
| OpenAI Python library | Connects to the Groq API |

## Getting Started

**Requirements:** Python 3.11 or above and Git.

### Installation

Clone the repository and open the project folder:

```bash
git clone https://github.com/enricadmello24-oss/CST1510_CW2.git
cd CST1510_CW2
```

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Load the earthquake data into the database:

```bash
python load_data.py
```

Run the application:

```bash
streamlit run main.py
```

### API Key Setup

The AI assistant requires a Groq API key.

- Open the `.streamlit` folder.
- Create a new file named secrets.toml.
- Add your API key:
  
  AI_API_KEY = "your-api-key-here"

**Do not upload your actual API key to GitHub.**

## How to Use

1. Register an account or log in.
2. Use the Data page to search and sort earthquake records.
3. Visit the Dashboard to view charts and statistics.
4. Use Manage to add, edit or delete records.
5. Open Ask AI to ask questions about the dataset.

## Project Structure

CST1510_CW2/
│
├── app_model/
│   ├── ai.py
│   ├── db.py
│   ├── schema.py
│   ├── session.py
│   ├── users.py
│   └── records.py
│
├── pages/
│   ├── 1_Data.py
│   ├── 2_Dashboard.py
│   ├── 3_Manage.py
│   └── 4_Ask_AI.py
│
├── DATA/
├── .streamlit/
│   └── secrets.toml.example
├── main.py
├── fetch_data.py
├── load_data.py
├── requirements.txt
└── README.md

## Security

- Passwords are hashed using bcrypt instead of being stored as plain text.
- API keys are stored separately from the main application code.
- User sessions are used to manage login status.
- Protected pages check whether a user is logged in before allowing access.

## Author

**Enrica D'Mello** · M01154570 · [GitHub](https://github.com/enricadmello24-oss/CST1510_CW2)

Built for CST1510 – Middlesex University

## Acknowledgements

- **Data**: USGS Earthquake API – used as the source of earthquake records.
- **Libraries**: Streamlit, Pandas, bcrypt and OpenAI Python library.
- **AI**: Groq API for the AI assistant.
- **Streamlit documentation**: Used as a reference for understanding Streamlit components, layouts and theme customisation.
- **Generative AI**: ChatGPT was used for code clarification, reviewing code, suggesting improvements, and helping with sentence structure and wording.
