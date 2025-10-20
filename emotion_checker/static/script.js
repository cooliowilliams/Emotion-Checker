const video = document.getElementById('webcam');
const emotionDisplay = document.getElementById('emotion');

// Access webcam
navigator.mediaDevices.getUserMedia({ video: true })
  .then(stream => { video.srcObject = stream; })
  .catch(err => console.error("Webcam access denied:", err));

// Capture frame & send to backend
function captureAndAnalyze() {
  const canvas = document.createElement('canvas');
  canvas.width = video.videoWidth;
  canvas.height = video.videoHeight;
  const ctx = canvas.getContext('2d');
  ctx.drawImage(video, 0, 0, canvas.width, canvas.height);

  const imageData = canvas.toDataURL('image/jpeg');

  fetch('/analyze', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ image: imageData })
  })
  .then(res => res.json())
  .then(data => {
    emotionDisplay.textContent = `Detected Emotion: ${data.emotion} ${data.emoji}`;
  })
  .catch(err => console.error(err));
}

// Send frame every 2 seconds
setInterval(captureAndAnalyze, 2000);
