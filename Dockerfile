FROM python:3.12-slim

# Устанавливаем зависимости для git, wget, и прочих утилит, нужных для huggingface-cli
RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    wget \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY reqs.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r reqs.txt &&\
    pip install -U "faster-whisper" "huggingface_hub[cli]"

RUN huggingface-cli download \
    --repo-type model Systran/faster-whisper-medium \
    --local-dir ./models/faster-whisper-medium \
    --local-dir-use-symlinks False

COPY . .
CMD ["streamlit", "run", "app.py", "--server.address", "0.0.0.0", "--server.port", "8080"]