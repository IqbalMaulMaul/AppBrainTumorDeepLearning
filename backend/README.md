# Backend FastAPI

Jalankan dari folder ini: `python -m uvicorn app.main:app --host 127.0.0.1 --port 8000` setelah memasang `requirements.txt`. Kedua checkpoint asli harus ada di `models/`.

`app/config.py`: konfigurasi; `app/ml.py`: arsitektur, validasi, transform dan registry; `app/images.py`: validasi decoder; `app/upload_limit.py`: batas body; `app/inference.py`: inferensi/schema; `app/main.py`: lifespan, routes dan CORS.

API docs: http://127.0.0.1:8000/docs. Tes: `python -m pytest -q`. Konsistensi notebook: `python tests/verify_notebook.py`. Selengkapnya ada di README root.
