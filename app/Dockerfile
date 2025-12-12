FROM python:3.13
WORKDIR /app
COPY . .
RUN pip install psycopg[binary]
CMD ["python", "main.py"]
