# Use Python 3.10 slim image
FROM python:3.10-slim
# Install Java (required by PySpark), wget, curl, git
RUN apt-get update && \
apt-get install -y default-jdk wget curl git && \
apt-get clean && rm -rf /var/lib/apt/lists/*

# Set JAVA_HOME for PySpark
ENV JAVA_HOME=/usr/lib/jvm/default-java
ENV PATH=$JAVA_HOME/bin:$PATH

# Install PySpark (includes Spark runtime) and findspark
RUN pip install --no-cache-dir pyspark findspark

# Set working directory inside container
WORKDIR /app

# Default command
CMD ["bash"]
