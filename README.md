# SmartAttend AI

An AI-powered attendance management system that uses real-time face recognition to automate student attendance recording.

## Features

- Real-time face recognition using OpenCV
- Multiple face detection and recognition
- Student registration with facial images
- Automatic date and time recording
- Daily duplicate attendance prevention
- SQLite database integration
- Interactive Streamlit dashboard
- Date-wise attendance reports
- CSV report export

## Technologies Used

- Python
- OpenCV
- Face Recognition
- Dlib
- NumPy
- Pandas
- SQLite
- Streamlit

## How It Works

1. Students register with their name, email and facial image.
2. The system generates facial encodings from registered images.
3. OpenCV captures live webcam frames.
4. Detected facial encodings are compared with registered encodings.
5. Euclidean distance is used to find the closest matching face.
6. Attendance is recorded for recognized students.
7. SQLite prevents duplicate daily attendance records.
8. Attendance reports are displayed through the Streamlit dashboard.

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the Application

Initialize the database:

```bash
python database.py
```

Launch the dashboard:

```bash
streamlit run dashboard.py
```

Register students through the dashboard.

Start face recognition in another terminal:

```bash
python main.py
```

Press Q to stop the webcam.

## Privacy and Limitations

This project is intended for educational purposes. Facial images and attendance records should only be collected with informed consent.

The system does not include liveness detection and may be vulnerable to photo-based spoofing. Recognition performance depends on image quality, lighting and camera conditions.

Private student data and facial images are excluded from the public repository.

## Author

Mohammed Nasik K