FROM python:3.9-slim
WORKDIR /app
COPY backend.py .
RUN pip install redis
EXPOSE 8080
CMD ["python", "backend.py"]
