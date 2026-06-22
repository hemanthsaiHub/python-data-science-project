# 🐍 Python Data Science Dashboard

A beginner-friendly project that teaches **pandas**, **numpy**, **seaborn**, and **matplotlib**
through a live web dashboard — deployable on [Render](https://render.com) for free.

---

## 📦 Libraries Explained

| Library | What it does in this project |
|---|---|
| **numpy** | Generates random student scores using `np.random.randint()` |
| **pandas** | Stores data in a DataFrame, groups by grade, computes stats |
| **matplotlib** | Base engine that draws all charts |
| **seaborn** | Makes beautiful charts on top of matplotlib |
| **Flask** | Web server that serves the dashboard |
| **gunicorn** | Production server used by Render |

---

## 🚀 How to Run Locally

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the app
python app.py

# 3. Open browser
# http://localhost:5000
```

---

## ☁️ Deploy on Render (Free)

1. Push this folder to a GitHub repository
2. Go to [render.com](https://render.com) → **New → Web Service**
3. Connect your GitHub repo
4. Set these settings:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Environment:** Python 3
5. Click **Deploy** — that's it! ✅

Render automatically uses `render.yaml` if present.

---

## 📁 Project Structure

```
data-science-project/
├── app.py              ← Main Python file (all the logic)
├── templates/
│   └── index.html      ← Dashboard HTML page
├── requirements.txt    ← Python libraries to install
├── render.yaml         ← Render deployment config
└── README.md           ← This file
```

---

## 📊 Charts in the Dashboard

- **Histogram** — score distribution with KDE curve (seaborn)
- **Bar Chart** — mean subject scores per grade (matplotlib + numpy)
- **Scatter Plot** — math vs science by grade (matplotlib)
- **Heatmap** — correlation matrix (seaborn + pandas `.corr()`)
- **Box Plot** — score spread per grade (seaborn)

## 🔗 API Endpoints

- `/api/data` → returns first 10 student rows as JSON
- `/api/summary` → returns grade counts + numpy statistics
