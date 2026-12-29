import pyttsx3
from pydub import AudioSegment
import os

#保存先フォルダ
output_dir = "audio"
os.makedirs(output_dir, exist_ok=True)


#音声のリスト
vlist ={ "janken":"じゃんけん、ぽん！",
        "aiko":"あいこで、しょ！",
        "win":"あなたの勝ち！",
        "lose":"あなたの負け！",
        "aiko2":"またあいこ！",
        "win2":"すごい!三連勝!"}

for name, text in vlist.items():
    moto = pyttsx3.init()
    voices = moto.getProperty("voices")

    moto.setProperty("rate", 150)
    moto.setProperty("volume", 1.0)
    moto.setProperty("voice", voices[44].id)
    aiff_path = os.path.join(output_dir, f"{name}.aiff")
    wav_path = os.path.join(output_dir, f"{name}.wav")

    moto.save_to_file(text,aiff_path)
    moto.runAndWait()
    del moto

    sound = AudioSegment.from_file(aiff_path,format="aiff")
    sound.export(wav_path,format="wav")

    if os.path.exists(aiff_path):
        os.remove(aiff_path)

print("すべての音声を作成しました。")