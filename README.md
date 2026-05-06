<<<<<<< HEAD
# **Insan Tanıma və İzləmə Sistemi (YOLOv8 + InsightFace + ByteTrack)**

## **📌 Məqsəd**
Bu layihə **video axınında insanları aşkarlamaq, izləmək və tanımaq** üçün hazırlanmışdır. Sistem **YOLOv8** ilə insanları aşkarlayır, **ByteTrack** ilə izləyir və **InsightFace** ilə üzləri tanıyır.

---

## **🔧 Texnologiyalar**
   **Komponent**       | **Texnologiya**          | **Versiya**       |
 |--------------------|--------------------------|-------------------|
 | Object Detection   | YOLOv8 (Ultralytics)     | 8.0.196           |
 | Tracking           | ByteTrack               | -                 |
 | Face Recognition   | InsightFace             | 0.7.3             |
 | Deep Learning      | PyTorch                 | 2.11.0            |
 | Video Processing   | OpenCV                  | 4.8.1.78          |
 | Containerization   | Docker                  | -                 |

---

## **🚀 Quraşdırma**
### **1. Tələb Olunanlar**
- Docker
- Python 3.10+

### **2. Docker ilə İşlətmək**
```bash
# 1. Docker Image build edin
docker build -t yolo-session .

# 2. Docker konteynerini işlətin
docker run -it --rm \
  -e YOLO_CONFIG_DIR=/tmp/Ultralytics \
  -v \$(pwd)/input_videos:/app/input_videos \
  -v \$(pwd)/output_videos:/app/output_videos \
  yolo-session
=======
# Object-Dedection
Insan tanıma və izləmə sistemi: YOLOv8 + ByteTrack + InsightFace ilə video axınında insanları aşkarlamaq, izləmək və tanımaq.
>>>>>>> 89a5e019c724c58f9c7b434a032c9289ea0e55c1
