# 🎬 Watchlist App

A full-stack movie tracking app built with **Python FastAPI** and **vanilla JavaScript**. Search for any movie, add it to your personal list, and keep track of what you've watched.

![Python](https://img.shields.io/badge/Python-3.12-blue?style=flat-square&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green?style=flat-square&logo=fastapi)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-yellow?style=flat-square&logo=javascript)
![SQLite](https://img.shields.io/badge/SQLite-3-lightgrey?style=flat-square&logo=sqlite)

---

## ✨ Features

- 🔍 **Movie Search** — Search any title via the OMDB API and get real poster images, descriptions and metadata
- ➕ **Add to Watchlist** — Click any result to add it with a custom rating and status
- ✅ **Track Progress** — Mark movies as *Watched* or *Want to Watch*
- 🗑️ **Delete** — Remove movies from your list
- 📊 **Stats** — See your total, watched and pending counts at a glance
- 🔎 **Filter & Search** — Filter by status and search within your own list

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, FastAPI, Uvicorn |
| Database | SQLite + SQLAlchemy ORM |
| Validation | Pydantic |
| External API | OMDB API |
| Frontend | HTML, CSS, Vanilla JavaScript |
| HTTP Client | httpx |

---

## 📁 Project Structure

```
watchlist-app/
├── backend/
│   ├── __init__.py
│   ├── main.py        # FastAPI app & endpoints
│   ├── models.py      # SQLAlchemy models
│   ├── schemas.py     # Pydantic schemas
│   └── database.py    # DB connection & session
├── frontend/
│   └── index.html     # Single-page frontend
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- A free OMDB API key from [omdbapi.com](https://www.omdbapi.com/apikey.aspx)

### Installation

**1. Clone the repository**
```bash
git clone https://github.com/Nikpar005/Watchlist-App.git
cd Watchlist-App
```

**2. Create and activate a virtual environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Add your OMDB API key**

Open `backend/main.py` and replace:
```python
OMDB_API_KEY = "your_api_key_here"
```

**5. Run the server**
```bash
uvicorn backend.main:app --reload
```

**6. Open the app**

- API docs → [http://localhost:8000/docs](http://localhost:8000/docs)
- Frontend → open `frontend/index.html` in your browser

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/movies` | Get all movies (optional `?status=` filter) |
| `POST` | `/movies` | Add a new movie |
| `DELETE` | `/movies/{id}` | Delete a movie |
| `PATCH` | `/movies/{id}` | Update movie status |
| `GET` | `/search?q=` | Search OMDB for movies |

---

## 📸 Screenshots

> _Add screenshots here after deployment_

---

## 🗺️ Roadmap

- [ ] User authentication
- [ ] Deploy to cloud (Render / VPS)
- [ ] TV show support
- [ ] Personal reviews & notes
- [ ] Sort by rating / date added

---

## 👤 Author

**Nikolaos Parliaros**  
Department of Digital Industry Technologies — National and Kapodistrian University of Athens  
📧 nikpar005@gmail.com  
🐙 [github.com/Nikpar005](https://github.com/Nikpar005)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
