# CV Image Analysis - Educational Enhancement

This repository contains an enhanced web-based demonstration of computer vision feature detectors and descriptors. The application allows users to learn about and experiment with different computer vision algorithms including Harris Corner detection, SIFT vs ORB comparison, and HOG pedestrian detection. This enhanced version includes comprehensive educational content with detailed explanations and image placeholders for visual learning.

## Educational Features

- **Comprehensive Algorithm Explanations**: Detailed mathematical and conceptual explanations of each algorithm
- **Visual Learning**: Image placeholders for educational illustrations (to be added by the user)
- **Interactive Demos**: Hands-on experience with real algorithms using uploaded images
- **Algorithm Comparison**: Comprehensive comparison with performance characteristics and use cases

## Technologies Used

- Python 3.8+
- Flask (web framework)
- OpenCV (computer vision library)
- NumPy (numerical computing)
- HTML/CSS/JavaScript (frontend)

## Enhanced Educational Content

### Harris Corner Detection
- Mathematical foundation of corner detection
- Harris response function explanation
- Detailed algorithm steps
- Characteristics and use cases

### SIFT vs ORB Comparison
- Complete SIFT algorithm steps (scale-space extrema detection, keypoint localization, orientation assignment, descriptor generation)
- ORB components (FAST detection, BRIEF descriptors, orientation compensation)
- Performance comparison and characteristics
- Patent information and licensing

### HOG Detection
- Mathematical foundation of gradient computation
- Detailed algorithm steps (preprocessing, gradient computation, cell histograms, block normalization, descriptor formation)
- HOG descriptor structure explanation
- Characteristics and applications

### Algorithm Comparison
- Comprehensive comparison table with detailed characteristics
- Feature detectors vs descriptors explanation
- Application-specific recommendations
- Performance trade-offs visualization

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Toneejake/cv-image-analysis.git
   cd cv-image-analysis
   ```

2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv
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

## Adding Educational Images

This enhanced version includes placeholders for educational images to improve understanding. To add images:

1. Create educational visualizations or find suitable images
2. Name them according to the specifications in `static/images/illustrations/README.md`
3. Place them in the `static/images/illustrations/` directory
4. The application will automatically use them in the educational content

## Project Structure

```
cv-image-analysis/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md              # This file
├── static/                # Static assets (CSS, JS, images)
│   ├── css/               # Stylesheets
│   ├── js/                # JavaScript files
│   ├── images/            # Images and illustrations
│   │   ├── banner/        # Banner images
│   │   └── illustrations/ # Educational image placeholders
│   └── uploads/           # Uploaded images (auto-created)
├── templates/             # HTML templates
│   ├── index.html         # Homepage with educational content
│   ├── harris.html        # Harris Corner Detection demo with enhanced explanations
│   ├── sift_orb_comparison.html  # SIFT vs ORB comparison with detailed content
│   ├── hog_demo.html      # HOG Detection demo with comprehensive explanations
│   └── comparison.html    # Algorithm comparison with detailed analysis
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
