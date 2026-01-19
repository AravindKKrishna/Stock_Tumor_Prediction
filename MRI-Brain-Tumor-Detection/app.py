from flask import Flask, request, render_template, jsonify, send_file, session
import numpy as np
from PIL import Image
import tensorflow as tf
import os
import logging
import pickle
from fpdf import FPDF

# Initialize logger
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.secret_key = "your_secret_key"

CNN = None  # Global variable for the CNN model

def load_model():
    """Load the CNN model"""
    global CNN
    if CNN is not None:
        return  # Model already loaded

    script_dir = os.path.dirname(__file__)
    model_json_path = os.path.join(script_dir, 'models', 'CNN_structure.json')
    
    with open(model_json_path, 'r') as json_file:
        model_json = json_file.read()
    
    try:
        CNN = tf.keras.models.model_from_json(model_json)
        weights_path = os.path.join(script_dir, 'models', 'CNN_weights.pkl')
        with open(weights_path, 'rb') as weights_file:
            weights = pickle.load(weights_file)
            CNN.set_weights(weights)
        CNN.compile(optimizer=tf.keras.optimizers.Adamax(learning_rate=0.001), 
                    loss='categorical_crossentropy', 
                    metrics=['accuracy'])
    except Exception as e:
        logger.error(f"Error loading model: {e}")

def get_model_prediction(image_path):
    """Retrieve prediction from the model for a given image path"""
    load_model()
    try:
        img = Image.open(image_path).resize((224, 224))
        if img.mode != 'RGB':
            img = img.convert('RGB')
        img_array = np.expand_dims(np.array(img), axis=0)
        prediction = CNN.predict(img_array)
        predicted_index = np.argmax(prediction[0])
        class_labels = ['glioma', 'meningioma', 'no tumor', 'pituitary']
        return class_labels[predicted_index]
    except Exception as e:
        logger.error(f"Error in get_model_prediction: {e}")
        return None

@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')

@app.route('/upload-image', methods=['POST'])
def upload_image():
    """Handle user-uploaded images and return predictions"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No selected file'}), 400
        if file:
            temp_path = os.path.join('static/uploads', file.filename)
            os.makedirs('static/uploads', exist_ok=True)
            file.save(temp_path)
            session['uploaded_image'] = temp_path  # Store image path in session
            predicted_label = get_model_prediction(temp_path)
            return jsonify({'predicted_label': predicted_label})
    except Exception as e:
        logger.error(f"Error in upload-image route: {e}")
        return jsonify({'error': 'An error occurred'}), 500

@app.route('/download_report', methods=['POST'])
def download_report():
    """Generate and download a PDF report"""
    data = request.json
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    
    # Title
    pdf.cell(200, 10, "Brain Tumor Classification Report", ln=True, align='C')
    pdf.ln(10)
    
    # User Details
    pdf.cell(200, 10, f"Name: {data['name']}", ln=True)
    pdf.cell(200, 10, f"Age: {data['age']}", ln=True)
    pdf.cell(200, 10, f"Blood Group: {data['bloodGroup']}", ln=True)
    pdf.cell(200, 10, f"Time: {data['timestamp']}", ln=True)
    pdf.cell(200, 10, f"Prediction: {data['prediction']}", ln=True)
    pdf.ln(10)

    # Retrieve uploaded image path
    image_path = session.get('uploaded_image')
    
    if image_path and os.path.exists(image_path):
        pdf.cell(200, 10, "Uploaded Image:", ln=True)
        
        # Convert to JPG if not already
        jpg_path = image_path.rsplit(".", 1)[0] + ".jpg"
        image = Image.open(image_path).convert("RGB")
        image.save(jpg_path, "JPEG")  # Convert and save as JPG
        
        pdf.image(jpg_path, x=10, y=pdf.get_y(), w=80)

    # Save PDF Report
    report_path = "static/report.pdf"
    pdf.output(report_path)

    return send_file(report_path, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
