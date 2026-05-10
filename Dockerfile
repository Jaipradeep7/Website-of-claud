FROM python:3.11-slim
WORKDIR /myapp
COPY portfolio/ .
EXPOSE 8080
CMD ["python3", "server.py"]
