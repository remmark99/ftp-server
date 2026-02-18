FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY server.py .

# Create the data directory
RUN mkdir -p /data
VOLUME /data

# Expose FTP port and passive ports
EXPOSE 21
EXPOSE 30000-30009

ENV FTP_USER=user
ENV FTP_PASSWORD=password
ENV FTP_PORT=21
ENV PASSIVE_PORTS_MIN=30000
ENV PASSIVE_PORTS_MAX=30009

CMD ["python", "server.py"]
