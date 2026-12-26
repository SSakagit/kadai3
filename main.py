import time
import cv2
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions, vision
from huggingface_hub import hf_hub_download

#モデルをダウンロード
model_path = hf_hub_download(
    repo_id='litert-community/MediaPipe-GestureRecognizer',
    filename='gesture_recognizer.task'
)

#描写のスタイルを取得
d_utils = vision.drawing_utils
d_styles = vision.drawing_styles
hand = vision.HandLandmarksConnections.HAND_CONNECTIONS

#1本の手を検出するモデルの設定
options = vision.GestureRecognizerOptions(
    base_options=BaseOptions(model_asset_path=model_path),
    running_mode=vision.RunningMode.VIDEO,
    num_hands=1
)
#カメラの設定
with vision.GestureRecognizer.create_from_options(options) as recognizer:
    #カメラオープン
    cap = cv2.VideoCapture(1)
    last_timestamp = 0

    while cap.isOpened():
        rat, frame = cap.read()

        if not rat:
            break
    #BGRをRGBに変換し、画像を作成
        rgb_f = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        m_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_f)

    #タイムスタンプ作成
        timestamp = int(time.monotonic() * 1000)
        if timestamp <= last_timestamp:
            timestamp = last_timestamp + 1
        timestamp = last_timestamp

        #ジェスチャー推論
        jes = recognizer.recognize_for_video(m_image,timestamp)

