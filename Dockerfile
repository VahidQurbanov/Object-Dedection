FROM python:3.10-slim

WORKDIR /app

# Sistem asılılıqları
RUN apt-get update && apt-get install -y \
    ffmpeg \
    libgl1 \
    libglib2.0-0 \
    g++ \
    cmake \
    git \
    wget \
    unzip \
    libssl-dev \
    && rm -rf /var/lib/apt/lists/*

# Python paketləri
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# InsightFace modelini əvvəlcədən yükləyin
RUN mkdir -p ./insightface_models && \
    wget -O ./insightface_models/buffalo_l.zip https://github.com/deepinsight/insightface/releases/download/v0.7/buffalo_l.zip && \
    unzip ./insightface_models/buffalo_l.zip -d ./insightface_models/ && \
    rm ./insightface_models/buffalo_l.zip

# Input və output qovluqlarını yaradın
RUN mkdir -p input_videos output_videos

# Kodunuzu kopyalayın
COPY . .

# Ultralytics konfiqurasiya qovluğunu təyin edin
ENV YOLO_CONFIG_DIR=/tmp/Ultralytics

CMD ["python", "session_tracking.py"]