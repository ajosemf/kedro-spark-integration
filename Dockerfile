FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/kedro_pyspark_demo kedro_pyspark_demo
COPY conf conf
COPY data/ data/

RUN mkdir -p conf/local conf/credentials

CMD ["python", "-m", "kedro_pyspark_demo.run"]
