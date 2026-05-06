import cv2
import numpy as np
import os
from datetime import datetime, timedelta
from ultralytics import YOLO
from insightface.app import FaceAnalysis

# Output qovluğunu yaradın
os.makedirs("output_videos", exist_ok=True)

# YOLOv8 modelini yükləyin (CPU-da)
model = YOLO('yolov8n.pt')

# InsightFace modelini yükləyin
app = FaceAnalysis(name='buffalo_l', root='./insightface_models')
app.prepare(ctx_id=0, det_size=(640, 640))

# Video faylını açın
cap = cv2.VideoCapture('input_videos/input_video.mp4')

# Output video üçün parametrlər
fps = int(cap.get(cv2.CAP_PROP_FPS))
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('output_videos/output_video.mp4', fourcc, fps, (width, height))

# Sessiya məlumatlarını saxlayın (tracker_id: {"embedding": [...], "last_seen": datetime})
session_data = {}

# Üz embedding-lərini çıxarmaq üçün funksiya
def extract_face_embeddings(frame, boxes):
    embeddings = []
    for box in boxes:
        x1, y1, x2, y2 = map(int, box)
        face_img = frame[y1:y2, x1:x2]
        faces = app.get(face_img)
        if faces:
            embeddings.append(faces[0].normed_embedding)  # Sadəcə ilk üzu götürün
    return embeddings

# Frame-ləri oxuyun və işləyin
frame_count = 0
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # YOLOv8 ilə insanları aşkar edin və izləyin (CPU-da)
    results = model.track(frame, conf=0.5, iou=0.7, tracker="bytetrack.yaml")
    annotated_frame = results[0].plot()

    # Aşkarlanmış insanların bounding box-larını və tracker ID-lərini alın
    boxes = []
    tracker_ids = []
    for result in results:
        for box, track_id in zip(result.boxes.xyxy, result.boxes.id):
            x1, y1, x2, y2 = map(int, box)
            boxes.append((x1, y1, x2, y2))
            if track_id is not None:
                tracker_ids.append(int(track_id.item()))

    # Sadəcə yeni tracker ID-lər üçün embedding-ləri çıxarın (5 saniyədə bir)
    if frame_count % 150 == 0:  # 5 saniyədə bir
        existing_tracker_ids = list(session_data.keys())  # ← DÜZGÜN: Key-lər tracker_id-lərdir
        new_tracker_indices = [i for i, tid in enumerate(tracker_ids) if tid not in existing_tracker_ids]

        if new_tracker_indices:
            current_time = datetime.now()
            new_boxes = [boxes[i] for i in new_tracker_indices]
            embeddings = extract_face_embeddings(frame, new_boxes)

            for i, embedding in enumerate(embeddings):
                tracker_id = tracker_ids[new_tracker_indices[i]]
                session_data[tracker_id] = {  # Tracker ID key olaraq
                    "embedding": embedding,
                    "last_seen": current_time
                }
                print(f"Yeni şəxs: Tracker ID {tracker_id}")

    # Eyni tracker ID-lər üçün sessiya məlumatlarını yeniləyin
    current_time = datetime.now()
    for tracker_id in tracker_ids:
        if tracker_id in session_data:
            session_data[tracker_id]["last_seen"] = current_time
            print(f"Eyni şəxs: Tracker ID {tracker_id} (sessiya yeniləndi)")

    # 30 dəqiqə keçmiş sessiyaları silin
    for tracker_id in list(session_data.keys()):
        time_diff = current_time - session_data[tracker_id]["last_seen"]
        if time_diff > timedelta(minutes=30):
            del session_data[tracker_id]
            print(f"Sessiya bitdi: Tracker ID {tracker_id} (30 dəqiqə keçdi)")

    # Output video üçün frame-i yazın
    out.write(annotated_frame)

    frame_count += 1

# Resursları azad edin
cap.release()
out.release()
cv2.destroyAllWindows()