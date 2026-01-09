import cv2

def analyze_video(video_path):
    cap = cv2.VideoCapture(video_path)

    anomaly_frames = 0
    total_frames = 0

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        total_frames += 1
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        blur_score = cv2.Laplacian(gray, cv2.CV_64F).var()

        # Safer threshold for real-world mobile videos
        if blur_score < 80:
            anomaly_frames += 1

    cap.release()

    if total_frames == 0:
        return 0

    anomaly_score = (anomaly_frames / total_frames) * 100
    return round(anomaly_score, 2)
