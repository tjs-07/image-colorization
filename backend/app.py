from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import numpy as np
import cv2
import os
import uuid

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
OUTPUT_FOLDER = os.path.join(BASE_DIR, 'outputs')

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

MODEL_DIR = os.path.join(BASE_DIR, "Models")

prototxt_path = os.path.join(MODEL_DIR, "colorization_deploy_v2.prototxt")
model_path = os.path.join(MODEL_DIR, "colorization_release_v2.caffemodel")
kernel_path = os.path.join(MODEL_DIR, "pts_in_hull.npy")


net = cv2.dnn.readNetFromCaffe(prototxt_path, model_path)
points = np.load(kernel_path)
points = points.transpose().reshape(2, 313, 1, 1)
net.getLayer(net.getLayerId('class8_ab')).blobs = [points.astype(np.float32)]
net.getLayer(net.getLayerId('conv8_313_rh')).blobs = [np.full([1, 313], 2.606, dtype='float32')]


def colorize_image(image_path, output_path):
    image = cv2.imread(image_path)

    normalized = image.astype('float32') / 255.0
    lab = cv2.cvtColor(normalized, cv2.COLOR_BGR2LAB)

    resized = cv2.resize(lab, (224, 224))
    L = cv2.split(resized)[0]
    L -= 50

    net.setInput(cv2.dnn.blobFromImage(L))
    ab = net.forward()[0].transpose((1, 2, 0))
    ab = cv2.resize(ab, (image.shape[1], image.shape[0]))

    L = cv2.split(lab)[0]
    colorized = np.concatenate((L[:, :, np.newaxis], ab), axis=2)
    colorized = cv2.cvtColor(colorized, cv2.COLOR_LAB2BGR)
    colorized = (255 * colorized).astype('uint8')

    cv2.imwrite(output_path, colorized)


@app.route('/api/colorize', methods=['POST'])
def colorize():
    if 'image' not in request.files:
        return jsonify({'success': False, 'message': 'No image uploaded'}), 400

    file = request.files['image']

    filename = f'{uuid.uuid4()}.jpg'
    input_path = os.path.join(UPLOAD_FOLDER, filename)
    output_name = f'colorized_{filename}'
    output_path = os.path.join(OUTPUT_FOLDER, output_name)

    file.save(input_path)
    colorize_image(input_path, output_path)

    return jsonify({
        'success': True,
        'originalImage': f'http://localhost:5000/uploads/{filename}',
        'colorizedImage': f'http://localhost:5000/outputs/{output_name}'
    })


@app.route('/uploads/<path:filename>')
def uploads(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)


@app.route('/outputs/<path:filename>')
def outputs(filename):
    return send_from_directory(OUTPUT_FOLDER, filename)


if __name__ == '__main__':
    app.run(debug=True)
