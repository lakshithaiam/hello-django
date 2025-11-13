FROM python:3.12-slim
WORKDIR /app
COPY app.py .
RUN pip install django gunicorn
EXPOSE 8000
CMD ["gunicorn", "app:application", "--bind", "0.0.0.0:8000"]