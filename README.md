# VisionAlert

Real-time camera monitoring web application designed to help deaf people detect objects or people approaching them.

![VisionAlert Logo](https://img.shields.io/badge/VisionAlert-v1.0-red)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Flask](https://img.shields.io/badge/Flask-3.0-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 🎯 Features

### Core Functionality
- **Live Camera Monitoring**: Real-time webcam feed streaming with minimal lag
- **Object Detection**: YOLOv8-based detection for people, vehicles, animals, and objects
- **Smart Detection Zone**: Configurable front zone for accurate alerts
- **Direction Detection**: Shows if object is on LEFT, RIGHT, or CENTER side
- **Confidence Threshold**: Adjustable detection sensitivity (30% - 95%)

### Alert System
- **🔊 Audio Alerts**: Loud alert sounds that loop until object disappears
- **🔴 Visual Alerts**: Flashing red border with large warning text
- **📱 Vibration Support**: Device vibration on mobile (if supported)
- **⏱️ Cooldown Timer**: 3-5 second cooldown to prevent repeated alerts

### Smart Features
- **🌙 Night Mode**: Enhanced visibility in low light conditions
- **👤 Person-Only Mode**: Detect only people, ignore other objects
- **📊 Detection Logs**: SQLite database with timestamp, object, confidence, direction
- **🎛️ User Settings**: Customizable detection zone, sensitivity, sounds

### Accessibility
- **♿ High Contrast Mode**: Improved visibility for visually impaired
- **🔤 Large Text**: Option for larger text size
- **🔲 Fullscreen Mode**: Immersive monitoring experience
- **📱 Mobile Compatible**: Responsive design for all devices

### Security
- **🔐 Authentication**: Login system with username/password
- **🛡️ Protected Routes**: Camera and settings require authentication
- **🔒 Camera Access Control**: Prevents multiple access conflicts

## 📋 Requirements

- Python 3.8 or higher
- Webcam or camera device
- Modern web browser (Chrome, Firefox, Edge, Safari)
- Minimum 4GB RAM
- 2GB free disk space

## 🚀 Installation

### Step 1: Clone or Download the Project

```bash
cd VisionAlert
```

### Step 2: Create Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Flask 3.0.0
- Flask-SocketIO 5.3.6
- OpenCV 4.8.1.78
- NumPy 1.24.3
- Ultralytics (YOLOv8) 8.0.196
- PyTorch 2.1.0
- And other dependencies

### Step 4: Download YOLO Model

The application will automatically download the YOLOv8 Nano model on first run. Alternatively, you can download it manually:

```bash
# The model will be downloaded automatically to models/yolov8n.pt
# Or download manually from:
# https://github.com/ultralytics/assets/releases/download/v0.0.0/yolov8n.pt
```

Place the downloaded file in the `models/` directory.

### Step 5: Add Alert Sounds (Optional but Recommended)

Add MP3 alert sounds to the `static/sounds/` directory:

- `alert.mp3` - Default alert sound
- `beep.mp3` - Simple beep sound
- `chime.mp3` - Pleasant chime sound

See `static/sounds/README.md` for detailed instructions on obtaining sounds.

**Note**: The application will work without sounds using visual alerts only.

### Step 6: Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## 🔐 Default Login Credentials

- **Username**: `admin`
- **Password**: `admin123`

**Important**: Change these credentials in production by modifying the database or adding user management functionality.

## 📖 Usage Guide

### 1. Login
- Open `http://localhost:5000` in your browser
- Enter default credentials (admin/admin123)
- Click "Login"

### 2. Start Monitoring
- Click "▶️ Start Detection" button
- Allow camera access when prompted
- The video feed will appear with detection zone (green rectangle)

### 3. Understanding the Interface

**Video Feed:**
- Green rectangle = Detection zone
- Red rectangles = Detected objects
- Labels show object name and confidence

**Control Panel:**
- Start/Stop detection button
- Fullscreen toggle
- Quick settings toggles
- Detection status display

**Alerts:**
- Red flashing banner appears when object detected
- Direction shown (LEFT/RIGHT/CENTER)
- Sound plays (if enabled)
- Device vibrates (on mobile)

### 4. View Logs
- Click "Logs" in navigation
- See detection history with:
  - Object type
  - Confidence score
  - Direction
  - Timestamp
- Clear logs with "Clear All Logs" button

### 5. Adjust Settings
- Click "Settings" in navigation
- Configure:
  - Sound alerts (on/off)
  - Detection sensitivity (30-95%)
  - Detection zone size (30-100%)
  - Person-only mode
  - Night mode
  - Alert sound choice
- Click "Save Settings" to apply

### 6. Keyboard Shortcuts
- `Space` - Toggle detection
- `F` - Toggle fullscreen
- `Escape` - Hide alert
- `S` - Toggle sound

## 🎨 Customization

### Change Detection Zone Size

Go to Settings → Detection Zone Size slider (30-100%)

### Adjust Sensitivity

Go to Settings → Detection Sensitivity slider (30-95%)

### Enable Person-Only Mode

Go to Settings → Person Only Mode checkbox

### Night Mode

Go to Settings → Night Mode checkbox
- Enhances brightness in low light
- Improves detection in dark environments

### High Contrast Mode

Go to Settings → High Contrast Mode checkbox
- Increases color contrast
- Better for visually impaired users

## 🔧 Troubleshooting

### Camera Not Working

**Problem**: "Error: Could not open camera"

**Solutions**:
1. Check if camera is connected
2. Close other applications using the camera
3. Try a different camera index in `app.py` (change `cv2.VideoCapture(0)` to `cv2.VideoCapture(1)`)
4. Check camera permissions in your OS

### YOLO Model Not Loading

**Problem**: "Error loading YOLO model"

**Solutions**:
1. Ensure internet connection for automatic download
2. Download model manually from: https://github.com/ultralytics/assets/releases/download/v0.0.0/yolov8n.pt
3. Place in `models/` directory
4. Check PyTorch installation: `pip install torch torchvision`

### High CPU Usage

**Problem**: Application uses too much CPU

**Solutions**:
1. Reduce detection sensitivity (higher threshold = fewer detections)
2. Use a smaller detection zone
3. Close other applications
4. Consider using a GPU if available (install CUDA version of PyTorch)

### Alerts Not Playing Sound

**Problem**: No sound on alerts

**Solutions**:
1. Check if sound files exist in `static/sounds/`
2. Ensure sound is enabled in settings
3. Check browser audio permissions
4. Test sound files manually in a media player

### SocketIO Connection Issues

**Problem**: Real-time alerts not working

**Solutions**:
1. Check browser console for errors
2. Ensure Flask-SocketIO is installed
3. Try refreshing the page
4. Check firewall settings

### Database Errors

**Problem**: SQLite database errors

**Solutions**:
1. Delete `database.db` and restart the application
2. Check write permissions in the application directory
3. Ensure SQLite is installed (usually included with Python)

## 📁 Project Structure

```
VisionAlert/
│
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── database.db           # SQLite database (created on first run)
├── README.md             # This file
│
├── models/               # YOLO model files
│   └── yolov8n.pt       # YOLOv8 Nano model (auto-downloaded)
│
├── static/              # Static files
│   ├── css/
│   │   └── style.css   # Main stylesheet
│   ├── js/
│   │   ├── main.js     # Monitoring page JavaScript
│   │   ├── logs.js     # Logs page JavaScript
│   │   └── settings.js # Settings page JavaScript
│   └── sounds/
│       ├── README.md   # Sound files instructions
│       ├── alert.mp3   # Default alert (add your own)
│       ├── beep.mp3    # Beep sound (add your own)
│       └── chime.mp3   # Chime sound (add your own)
│
└── templates/           # HTML templates
    ├── index.html      # Main monitoring page
    ├── logs.html       # Detection logs page
    ├── settings.html   # Settings page
    └── login.html      # Login page
```

## 🔌 API Endpoints

### Public Routes
- `GET /` - Redirect to login or monitoring page
- `GET /login` - Login page
- `POST /login` - Authenticate user

### Protected Routes (Require Login)
- `GET /` - Monitoring page
- `GET /video_feed` - Live video stream
- `GET /logs` - Detection logs page
- `GET /settings` - Settings page

### API Endpoints
- `POST /api/start_detection` - Start object detection
- `POST /api/stop_detection` - Stop object detection
- `GET /api/settings` - Get current settings
- `POST /api/settings` - Update settings
- `POST /api/clear_logs` - Clear detection logs

### SocketIO Events
- `connect` - Client connects
- `disconnect` - Client disconnects
- `alert` - Alert sent to client
- `ping` - Keep-alive ping
- `pong` - Keep-alive response

## 🛠️ Development

### Adding New Detection Classes

Edit `app.py` and modify the detection logic in the `process_frame` function:

```python
# Add custom class filtering
if class_name in ['your_custom_class']:
    # Handle custom detection
    pass
```

### Changing Alert Sounds

Replace MP3 files in `static/sounds/`:
- `alert.mp3` - Default alert
- `beep.mp3` - Beep sound
- `chime.mp3` - Chime sound

### Modifying Detection Zone

Edit the `get_detection_zone` function in `app.py`:

```python
def get_detection_zone(frame_width, frame_height):
    # Custom zone calculation
    zone_width = int(frame_width * 0.8)  # 80% width
    zone_height = int(frame_height * 0.9)  # 90% height
    # ... rest of function
```

### Adding New Users

Access SQLite database directly:

```python
import sqlite3

conn = sqlite3.connect('database.db')
cursor = conn.cursor()
cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)',
              ('newuser', 'newpassword'))
conn.commit()
conn.close()
```

## 📊 Performance Optimization

The application includes several optimizations:

1. **Threading**: Camera capture runs in separate thread
2. **Frame Resizing**: Frames are resized to 640x480 for faster processing
3. **Async SocketIO**: Real-time alerts use async communication
4. **Cooldown Timer**: Prevents excessive alerts
5. **Detection Zone**: Reduces processing area

For better performance:
- Use GPU-accelerated PyTorch (CUDA)
- Reduce detection zone size
- Increase confidence threshold
- Use a faster camera with higher FPS

## 🔒 Security Considerations

### Current Security Features
- Basic authentication system
- Protected camera route
- Session management
- Input validation

### Recommendations for Production
1. **Change Default Credentials**: Modify default admin password
2. **Add HTTPS**: Use SSL/TLS for encrypted communication
3. **Rate Limiting**: Implement rate limiting on API endpoints
4. **CSRF Protection**: Add CSRF tokens for forms
5. **Password Hashing**: Use password hashing (bcrypt) instead of plain text
6. **Input Sanitization**: Sanitize all user inputs
7. **Firewall**: Configure firewall to restrict access
8. **Regular Updates**: Keep dependencies updated

## 📱 Mobile Support

The application is fully responsive and works on:
- iOS (Safari)
- Android (Chrome, Firefox)
- Tablets

Mobile-specific features:
- Vibration alerts (if supported)
- Touch-friendly interface
- Responsive layout
- Large text option

## 🌐 Browser Compatibility

Tested and working on:
- Chrome 90+
- Firefox 88+
- Edge 90+
- Safari 14+

## 📝 License

This project is provided as-is for educational and accessibility purposes.

## 🤝 Contributing

Contributions are welcome! Areas for improvement:
- Add more detection models
- Improve UI/UX
- Add more accessibility features
- Optimize performance
- Add more languages

## 📧 Support

For issues and questions:
1. Check the Troubleshooting section
2. Review error messages in browser console
3. Check Python terminal output
4. Ensure all dependencies are installed

## 🎯 Future Enhancements

Potential features for future versions:
- Multiple camera support
- Cloud storage for logs
- Mobile app (React Native)
- Voice commands
- Integration with smart home devices
- AI-powered learning
- Custom alert patterns
- Multi-language support
- Export logs to CSV/PDF

## 🙏 Acknowledgments

- **YOLOv8** by Ultralytics for object detection
- **Flask** for web framework
- **OpenCV** for computer vision
- **SocketIO** for real-time communication

## 📄 Version History

### v1.0.0 (2024)
- Initial release
- YOLOv8 integration
- Real-time alerts
- Web dashboard
- Detection logs
- User settings
- Authentication system
- Mobile support