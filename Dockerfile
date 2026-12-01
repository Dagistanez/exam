FROM python:3.12-alpine

WORKDIR /app

COPY requiremets.txt .
RUN pip install --no-cache-dir -r requiremets.txt

COPY app.py .

CMD ["python", "app.py"]