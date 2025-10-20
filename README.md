# End-to-End ELT-пайплайн на Docker (Airflow, ClickHouse, dbt)

Этот проект демонстрирует полный цикл ELT-пайплайна, полностью контейнеризированного с помощью Docker.

* **Оркестрация:** Apache Airflow
* **Хранилище:** ClickHouse
* **Трансформации:** dbt
* **Извлечение:** Python
* **Среда:** Docker Compose



## 🚀 Как запустить

**Пререквизиты:**
* Docker
* Docker Compose

1.  **Клонируйте репозиторий:**
    ```bash
    git clone [https://github.com/ваш_ник/data-pipeline-docker.git](https://github.com/ваш_ник/data-pipeline-docker.git)
    cd data-pipeline-docker
    ```

2.  **Инициализируйте Airflow (только в первый раз):**
    Это создаст пользователя `admin` с паролем `admin`.
    ```bash
    docker-compose run --rm airflow db init
    docker-compose run --rm airflow users create \
        --username admin \
        --password admin \
        --firstname Admin \
        --lastname User \
        --role Admin \
        --email admin@example.com
    ```

3.  **Запустите все сервисы:**
    ```bash
    docker-compose up --build -d
    ```

4.  **Откройте Airflow UI:**
    * Перейдите в `http://localhost:8080`
    * Войдите с логином `admin` и паролем `admin`.

5.  **Активируйте и запустите DAG:**
    * Найдите DAG с `dag_id` = `crypto_elt_pipeline`.
    * Переведите переключатель "Pause" в положение "On" (сделать его активным).
    * Нажмите кнопку "Play" (Run DAG), чтобы запустить пайплайн вручную.

6.  **Проверьте данные в ClickHouse:**
    * Вы можете использовать любой SQL-клиент (DBeaver, DataGrip) для подключения к ClickHouse по адресу `localhost:8123` (пользователь `default`, без пароля).
    * Выполните запрос:
        ```sql
        SELECT * FROM default.fct_hourly_prices;
        ```