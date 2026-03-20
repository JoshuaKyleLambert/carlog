FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p /data
RUN chmod +x scripts/start-web.sh scripts/start-dev.sh

ENV FLASK_APP=run.py \
    FLASK_ENV=production \
    DATABASE_URL=sqlite:////data/carlog.db \
    SECRET_KEY=change-me

EXPOSE 5000

CMD ["./scripts/start-web.sh"]
