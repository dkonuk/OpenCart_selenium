FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# We Do NOT copy the rest of your Python files here.


CMD ["tail", "-f", "/dev/null"]
