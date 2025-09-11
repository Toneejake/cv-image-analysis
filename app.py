import os
import cv2
import numpy as np
from flask import Flask, render_template, request, redirect, url_for, send_from_directory
from werkzeug.utils import secure_filename
from PIL import Image

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Allowed file extensions
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def harris_corner_detection(image_path):
    """Apply Harris Corner Detection to an image"""
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Apply Harris corner detection
    gray = np.float32(gray)
    dst = cv2.cornerHarris(gray, 2, 3, 0.04)
    
    # Result is dilated for marking the corners
    dst = cv2.dilate(dst, None)
    
    # Threshold for an optimal value, it may vary depending on the image
    img[dst > 0.01 * dst.max()] = [0, 0, 255]  # Mark corners in red
    
    # Save result
    filename = os.path.basename(image_path)
    name, ext = os.path.splitext(filename)
    output_path = os.path.join(app.config['UPLOAD_FOLDER'], f"{name}_harris{ext}")
    cv2.imwrite(output_path, img)
    
    return f"uploads/{name}_harris{ext}"

def sift_orb_comparison(image_path):
    """Compare SIFT and ORB feature detection"""
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # SIFT detection
    sift = cv2.SIFT_create()
    kp1 = sift.detect(gray, None)
    img_sift = cv2.drawKeypoints(img, kp1, None, color=(0, 255, 0), flags=0)
    
    # ORB detection
    orb = cv2.ORB_create()
    kp2 = orb.detect(gray, None)
    img_orb = cv2.drawKeypoints(img, kp2, None, color=(255, 0, 0), flags=0)
    
    # Save results
    filename = os.path.basename(image_path)
    name, ext = os.path.splitext(filename)
    
    output_sift_path = os.path.join(app.config['UPLOAD_FOLDER'], f"{name}_sift{ext}")
    output_orb_path = os.path.join(app.config['UPLOAD_FOLDER'], f"{name}_orb{ext}")
    
    cv2.imwrite(output_sift_path, img_sift)
    cv2.imwrite(output_orb_path, img_orb)
    
    return f"uploads/{name}_sift{ext}", f"uploads/{name}_orb{ext}"

def hog_detection(image_path):
    """Apply HOG pedestrian detection"""
    img = cv2.imread(image_path)
    
    # Initialize HOG descriptor
    hog = cv2.HOGDescriptor()
    hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())
    
    # Detect people
    boxes, weights = hog.detectMultiScale(img, winStride=(8, 8))
    
    # Draw bounding boxes
    for (x, y, w, h) in boxes:
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
    
    # Save result
    filename = os.path.basename(image_path)
    name, ext = os.path.splitext(filename)
    output_path = os.path.join(app.config['UPLOAD_FOLDER'], f"{name}_hog{ext}")
    cv2.imwrite(output_path, img)
    
    return f"uploads/{name}_hog{ext}"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/harris', methods=['GET', 'POST'])
def harris():
    if request.method == 'POST':
        if 'file' not in request.files:
            return redirect(request.url)
        file = request.files['file']
        if file.filename == '':
            return redirect(request.url)
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            result_image = harris_corner_detection(filepath)
            return render_template('harris.html', original_image=f"uploads/{filename}", result_image=result_image)
    return render_template('harris.html')

@app.route('/sift-orb', methods=['GET', 'POST'])
def sift_orb():
    if request.method == 'POST':
        if 'file' not in request.files:
            return redirect(request.url)
        file = request.files['file']
        if file.filename == '':
            return redirect(request.url)
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            sift_image, orb_image = sift_orb_comparison(filepath)
            return render_template('sift_orb_comparison.html', 
                                 original_image=f"uploads/{filename}", 
                                 sift_image=sift_image, 
                                 orb_image=orb_image)
    return render_template('sift_orb_comparison.html')

@app.route('/hog', methods=['GET', 'POST'])
def hog():
    if request.method == 'POST':
        if 'file' not in request.files:
            return redirect(request.url)
        file = request.files['file']
        if file.filename == '':
            return redirect(request.url)
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            result_image = hog_detection(filepath)
            return render_template('hog_demo.html', original_image=f"uploads/{filename}", result_image=result_image)
    return render_template('hog_demo.html')

@app.route('/comparison')
def comparison():
    return render_template('comparison.html')

@app.route('/static/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    # For development
    # app.run(debug=True)
    
    # For production
    app.run(debug=False, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
