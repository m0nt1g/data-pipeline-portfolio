# Берем официальный образ Airflow
FROM apache/airflow:2.7.1-python3.10

# Устанавливаем наши Python-библиотеки
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt