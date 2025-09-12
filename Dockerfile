FROM python:3.10-slim


RUN apt-get update && apt-get install -y \
    default-jdk \
    procps \
    && rm -rf /var/lib/apt/lists/*

RUN JAVA_HOME=$(dirname $(dirname $(readlink -f $(which java)))) && \
    echo "export JAVA_HOME=$JAVA_HOME" >> /etc/profile && \
    echo "JAVA_HOME=$JAVA_HOME" >> /etc/environment && \
    echo "PATH=$JAVA_HOME/bin:$PATH" >> /etc/environment

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

### only for production environment
# COPY src/kedro_pyspark_demo kedro_pyspark_demo
# COPY conf conf
# COPY data/ data/

### only for production environment
# CMD ["python", "-m", "kedro_pyspark_demo.run"]
