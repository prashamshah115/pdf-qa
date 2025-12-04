FROM python:3.11-slim

WORKDIR /app

COPY backend/ ./backend/
COPY requirements.txt ./requirements.txt

RUN pip install --no-cache-dir -r requirements.txt

ENV PORT=8000

EXPOSE 8000

CMD ["python", "backend/server.py"]


