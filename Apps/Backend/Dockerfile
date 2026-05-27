FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Ensure data directory exists
RUN mkdir -p /app/data

EXPOSE 8000

ENV SQLITE_DB_PATH=/app/data/food_waste.db
ENV DB_PROVIDER=sqlite

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
