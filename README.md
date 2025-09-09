# CV Image Analysis

This repository contains a web-based demonstration of computer vision feature detectors and descriptors. The application allows users to learn about and experiment with different computer vision algorithms including Harris Corner detection, SIFT vs ORB comparison, and HOG pedestrian detection.

## Features

- **Harris Corner Detection**: Learn about and experiment with Harris Corner Detection algorithm
- **SIFT vs ORB Comparison**: Compare SIFT and ORB feature detection algorithms
- **HOG Detection**: Explore Histogram of Oriented Gradients for pedestrian detection
- **Algorithm Comparison**: Comprehensive comparison of all algorithms with recommendations

## Technologies Used

- Python 3.8+
- Flask (web framework)
- OpenCV (computer vision library)
- NumPy (numerical computing)
- HTML/CSS/JavaScript (frontend)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Toneejake/cv-image-analysis.git
   cd cv-image-analysis
   ```

2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the Flask application:
   ```bash
   python app.py
   ```

2. Open your web browser and navigate to `http://localhost:5000`

3. Explore the different demos:
   - Harris Corner Detection
   - SIFT vs ORB Comparison
   - HOG Detection
   - Algorithm Comparison

## Project Structure

```
cv-image-analysis/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md              # This file
├── static/                # Static assets (CSS, JS, images)
│   ├── css/               # Stylesheets
│   ├── js/                # JavaScript files
│   └── uploads/           # Uploaded images (auto-created)
├── templates/             # HTML templates
│   ├── index.html         # Homepage
│   ├── harris.html        # Harris Corner Detection demo
│   ├── sift_orb_comparison.html  # SIFT vs ORB comparison
│   ├── hog_demo.html      # HOG Detection demo
│   └── comparison.html    # Algorithm comparison
└── assets/                # Sample images and documentation
    └── sample_images/     # Sample images for demos
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- This project was created as part of a computer vision course assignment
- Thanks to the OpenCV and Flask communities for their excellent documentation and resources