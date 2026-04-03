# Spatial AI Hand Controller

An AI-powered system designed to control Windows interfaces and games using computer vision. This project was developed as part of a Deep Learning course.

## 📁 Project Structure
- **`dino_controlle.py`**: The primary demo script. Uses hand vertical movement to control the Google Dino Game (Jump & Duck). Optimized for low latency.
- **`mouse_controller_v1.py`**: Experimental version for mouse movement and clicking.
- **`broken_main.py`**: Archive of early-stage development and structure.
- **`requirements.txt`**: List of necessary Python libraries.

## How to Run
1. make sure you have Python 3.10.11 installed (or any version between 3.9 and 3.12).

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
    ```
3. run the Dino demo:
    ```python
    python dino_controlle.py
    ```

## Technical Details

    Back-end: MediaPipe Hands (Legacy solution).

    Optimization: Resolution downscaling and buffer management for CPU-only performance.