# Histogram Matching Studio

A web-based image processing application that matches the histogram of a source image to a reference image.

## Features
- Upload source and reference images
- RGB color matching or grayscale intensity matching
- View source, reference, and processed images
- Compare histograms
- Download output image as PNG
- Explanation of the algorithm

## Setup (Windows / VS Code)

1. Install Python 3.10+.
2. Open this folder in VS Code.
3. Open the terminal and run:

```bash
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

If PowerShell blocks activation, you can run the environment's Python directly:

```bash
venv\Scripts\python.exe -m pip install -r requirements.txt
venv\Scripts\python.exe -m streamlit run app.py
```

Streamlit opens the application in your browser, normally at `http://localhost:8501`.

## Algorithm

Histogram matching maps pixel values based on cumulative distribution functions (CDFs).
The source image's CDF is matched against the reference image's CDF, producing an intensity mapping.
The app uses `skimage.exposure.match_histograms`.

## Project files
- `app.py`: Streamlit UI and processing algorithm
- `requirements.txt`: dependencies
