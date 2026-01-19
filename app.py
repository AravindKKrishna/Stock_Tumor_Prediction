from flask import Flask, request, render_template, url_for, send_file, jsonify, session
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import load_img, img_to_array
import os
from fpdf import FPDF
from PIL import Image  # To handle image conversion
from datetime import datetime

app = Flask(__name__)
app.secret_key = "your_secret_key"  # Required for session storage

MODEL_PATH = "ensemble_model.h5"
model = load_model(MODEL_PATH)

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def preprocess_image(image_path):
    img = load_img(image_path, target_size=(224, 224))
    img_array = img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array /= 255.0  
    return img_array

@app.route('/', methods=['GET', 'POST'])
def upload_predict():
    if request.method == 'POST':
        if 'file' not in request.files:
            return "No file part"
        file = request.files['file']
        if file.filename == '':
            return "No selected file"
        
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)
        
        # Store the filepath in session to use it later
        session['uploaded_image'] = filepath
        
        preprocessed_image = preprocess_image(filepath)
        prediction = model.predict(preprocessed_image)
        
        result = "Brain stroke Detected" if prediction[0][0] > 0.66 else "Normal"
        return render_template('index.html', prediction=result, image_path=url_for('static', filename=f'uploads/{file.filename}'))
    
    return render_template('index.html', prediction=None, image_path=None)

@app.route('/download_report', methods=['POST'])
def download_report():
    data = request.json
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    # Title
    pdf.cell(200, 10, "Brain stroke Report", ln=True, align='C')
    pdf.ln(10)
    
    # User Information
    pdf.cell(200, 10, f"Name: {data['name']}", ln=True)
    pdf.cell(200, 10, f"Age: {data['age']}", ln=True)
    pdf.cell(200, 10, f"Blood Group: {data['bloodGroup']}", ln=True)
    pdf.cell(200, 10, f"Time: {data['timestamp']}", ln=True)
    pdf.cell(200, 10, f"Prediction: {data['prediction']}", ln=True)
    pdf.ln(10)

    # Retrieve saved image path from session
    image_path = session.get('uploaded_image')

    if image_path and os.path.exists(image_path):
        pdf.cell(200, 10, "Uploaded Image:", ln=True)

        # Convert image to JPG if not already
        jpg_path = image_path.rsplit(".", 1)[0] + ".jpg"
        image = Image.open(image_path).convert("RGB")
        image.save(jpg_path, "JPEG")  # Convert and save as JPG
        
        pdf.image(jpg_path, x=10, y=pdf.get_y(), w=80)

    # Save PDF Report
    report_path = "static/report.pdf"
    pdf.output(report_path)

    return send_file(report_path, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True, port=9000)
