import time
import cv2
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions, vision
from huggingface_hub import hf_hub_download
import random
import subprocess
from pathlib import Path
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

    play_jan = False

    while cap.isOpened():
        rat, frame = cap.read()
        if not rat:
            break

        cv2.imshow("janken camera", frame)
        if not play_jan:
            subprocess.run(["afplay", "audio/janken.wav"])
            play_jan = True
            continue
    #BGRをRGBに変換し、画像を作成
        rgb_f = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        m_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_f)

    #タイムスタンプ作成
        timestamp = int(time.monotonic() * 1000)
        if timestamp <= last_timestamp:
            timestamp = last_timestamp + 1
        last_timestamp = timestamp

        #ジェスチャー推論
        jes = recognizer.recognize_for_video(m_image,timestamp)

        #ジェスチャーを表示
        if jes.gestures:
            top_gesture = jes.gestures[0][0]
            name = top_gesture.category_name

            if name == "Closed_Fist":
                user_hand = "グー"
            elif name == "Victory":
                user_hand = "チョキ"
            elif name == "Open_Palm":
                user_hand = "パー"
            else:
                user_hand = None #関係ない手の動き
            #ターミナルに表示して確認
            if user_hand:
                print(f"{user_hand}")

                #コンピュータ側の出し手
                hands = ["グー","チョキ", "パー"]
                h = random.randint(0,2)
                com = hands[h]
                print(f"PC: {com}")

                #勝率判定
                #あいこの場合
                if user_hand == com:
                    result = "あいこ!"
                    subprocess.run(["afplay", "audio/aiko.wav"])
                    time.sleep(0.5)

                elif ((user_hand =="グー" and com =="チョキ") or (user_hand == "チョキ" and com == "パー") or (user_hand == "パー" and com== "グー")):
                    print("あなたの勝ち！")
                    subprocess.run(["afplay", "audio/win.wav"])
                    break
                else:
                    print("あなたの負け！")
                    subprocess.run(["afplay", "audio/lose.wav"])
                    break


        #画面表示
        cv2.imshow("janken camera", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    
cap.release()
cv2.destroyAllWindows()