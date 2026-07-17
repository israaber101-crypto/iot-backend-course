# Week 5 — Computer vision with OpenCV

## Learning objectives

- Read and manipulate images as NumPy arrays with OpenCV
- Apply preprocessing operations (resize, grayscale, threshold, contour detection)
- Expose a computer vision pipeline as a REST endpoint
- Stream processed video frames over HTTP (MJPEG)

## Lab goal

Build a **vision microservice** with two endpoints:
- `POST /analyze` — accepts an image, returns detected objects as JSON
- `GET /stream` — streams a live MJPEG feed of processed frames

## Note on OpenCV headless

The course uses `opencv-python-headless` (already in `requirements.txt`).
This version has no GUI dependencies, making it safe to run on servers and inside Docker.
Do not use `cv2.imshow()` — it will fail in headless environments.

## No camera? No problem

The lab includes a fallback that reads from a sample video file.
Place any `.mp4` file in `lab/starter/` and set `VIDEO_SOURCE=sample.mp4` in your `.env`.

## Key concepts

- Images are 3D NumPy arrays: `(height, width, channels)`
- Color space matters: OpenCV uses BGR by default, not RGB
- `StreamingResponse` in FastAPI for efficient binary streaming
- Base64 encoding for sending images in JSON (bandwidth tradeoff vs multipart)
