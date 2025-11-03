FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "llm_auto_drafter_mvp.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
