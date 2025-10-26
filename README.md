# Whisper Transcriber (Streamlit + faster-whisper)

A lightweight Streamlit web app for audio transcription using **faster-whisper**.

## Features

* Upload audio files (`.wav/.mp3/.m4a/.flac/.ogg`)
* Speech recognition with VAD filter
* Segments with timestamps + full transcript
* Runs on CPU or GPU (CUDA) if available

---

## Requirements

* **Docker** (and Docker Desktop on Windows/macOS)
* (Optional) **CUDA** and NVIDIA drivers if you want to use GPU
* **Hugging Face CLI** to download a model (one-time setup):

  ```bash
  pip install -U "huggingface_hub[cli]"
  ```

---

## 1) Download a faster-whisper model

Pick a model size (e.g., `medium`) and download it into the local `./models` directory:

```bash
# example: medium
huggingface-cli download \
  --repo-type model Systran/faster-whisper-medium \
  --local-dir ./models/faster-whisper-medium \
  --local-dir-use-symlinks False
```

> You can use any model from the `faster-whisper` family (tiny, base, small, medium, large-v2, etc.).
> The full list is available on Hugging Face.

---

## 2) Configure the app

In `config.py`, set the path to the downloaded model and the device/compute parameters:

```python
model: str = "models/faster-whisper-medium"
```

> Note: when running in Docker, your local `./models` directory will be mounted to `/app/models`.
> That’s why it’s convenient to set `model` to `models/<downloaded_model_folder>`.

---

## 3) Build the Docker image

You already have a Dockerfile. Build the image:

```bash
docker build -t whisper-transcriber:latest .
```

---

## 4) Run the container

### Option A: CPU

```bash
docker run --rm -p 8080:8080 \
  -v "$PWD/models:/app/models" \
  --name whisper-transcriber \
  whisper-transcriber:latest
```

Open: [http://host_ip:8080](http://host_ip:8080)

### Option B: GPU (CUDA)

Ensure NVIDIA drivers are installed and Docker GPU support is enabled. Then:

```bash
docker run --rm -p 8080:8080 \
  --gpus=all \
  -e CONFIG_DEVICE=cuda \
  -e CONFIG_COMPUTE_TYPE=float16 \
  -v "$PWD/models:/app/models" \
  --name whisper-transcriber \
  whisper-transcriber:latest
```

---

## Usage

1. Open `http://host_ip:8080` in your browser.
2. Upload an audio file.
3. Click **“Transcribe”**.
4. View the per-segment transcript (with timestamps) and the full text.
