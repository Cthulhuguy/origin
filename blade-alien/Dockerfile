FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
ENV PORT=8080
ENV TABLE_LEDGER_DATA=/data
ENV TABLE_LEDGER_UPLOADS=/data/uploads
EXPOSE 8080
CMD ["sh", "-c", "python fly_boot.py && gunicorn --bind [::]:${PORT:-8080} --workers 1 --threads 8 --timeout 120 app:app"]
