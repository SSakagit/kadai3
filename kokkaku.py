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

