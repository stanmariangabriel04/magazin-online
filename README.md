# Magazin online (Proiect III)

REST API (Python, FastAPI) + Single Page Application (React, Vite).
Versiunea 0.2: autentificare, categorii, produse, teste, SPA conectat la API.

## Pornire backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate          # Windows   (Linux/Mac: source .venv/bin/activate)
pip install -r requirements.txt
python -m app.seed              # creează admin + date de test
uvicorn app.main:app --reload
```

- API: http://localhost:8000
- Swagger: http://localhost:8000/docs
- Admin de test: `admin@magazin.ro` / `admin123`

## Teste

```bash
cd backend
pytest -v
```

## Pornire frontend

```bash
cd frontend
npm install
npm run dev
```

Aplicația: http://localhost:5173 (backend-ul trebuie să ruleze).
