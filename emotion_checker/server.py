import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'

from flask import Flask, render_template, request, jsonify
from deepface import DeepFace
import cv2
import numpy as np
import base64

app = Flask(__name__)

# --- Emoji Mapping ---
EMOJI_MAP = {
    "happy": "😄",
    "sad": "😢",
    "angry": "😠",
    "surprise": "😲",
    "fear": "😨",
    "disgust": "🤢",
    "neutral": "😐"
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze_emotion():
    try:
        # Get image data from frontend
        data = request.json['image']
        img_data = base64.b64decode(data.split(',')[1])
        np_arr = np.frombuffer(img_data, np.uint8)
        frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # --- Updated Emotion Analysis ---
        result = DeepFace.analyze(
            frame,
            actions=['emotion'],
            enforce_detection=False,
            detector_backend='retinaface'  # accurate face detection
        )

        dominant_emotion = result[0]['dominant_emotion']
        emoji = EMOJI_MAP.get(dominant_emotion.lower(), "😐")

        return jsonify({
            'emotion': dominant_emotion,
            'emoji': emoji
        })
    except Exception as e:
        print("Error:", e)
        return jsonify({'emotion': 'No face detected', 'emoji': '😐'})

if __name__ == '__main__':
    app.run(debug=True)



