FROM python:3.12-alpine

WORKDIR /app

# При необходимости можно указать requiremets.txt или requirements.txt
COPY requiremets.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
