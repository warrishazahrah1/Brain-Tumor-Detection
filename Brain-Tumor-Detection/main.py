# Import libraries
from flask import Flask, render_template, request
import numpy as np
import os

# Try importing tensorflow model
try:
    from tensorflow.keras.models import load_model
    from tensorflow.keras.preprocessing.image import load_img, img_to_array
    model = load_model("models/model.h5")
except:
    model = None

# Flask app
app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Class labels
class_labels = ['pituitary', 'glioma', 'notumor', 'meningioma']


# Prediction function
def predict_tumor(image_path):

    if model is None:
        return "Model not loaded", "0%"

    IMAGE_SIZE = 128

    img = load_img(image_path, target_size=(IMAGE_SIZE, IMAGE_SIZE))
    img_array = img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    predictions = model.predict(img_array)

    index = np.argmax(predictions)
    confidence = np.max(predictions)

    label = class_labels[index]

    if label == "notumor":
        result = "No Tumor"
    else:
        result = f"Tumor: {label}"

    return result, f"{confidence*100:.2f}%"


# Home Page
@app.route("/", methods=["GET", "POST"])
def index():

    result = None
    confidence = None
    filename = None

    if request.method == "POST":

        file = request.files["file"]

        if file:

            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)

            result, confidence = predict_tumor(filepath)

            filename = file.filename

    return render_template(
        "index.html",
        result=result,
        confidence=confidence,
        filename=filename
    )


# Run server
if __name__ == "__main__":
    app.run(debug=True)