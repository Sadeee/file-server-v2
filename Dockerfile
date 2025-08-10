FROM python:3.11-slim
WORKDIR /app
VOLUME ["/serverdata"]
COPY app/server.py .
EXPOSE 9000
CMD ["python", "server.py"]

