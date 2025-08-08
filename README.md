# Control Mate - Accessibility Solutions for Differently Abled People

## 🌟 Project Overview

Control Mate is a comprehensive accessibility solution designed to empower people with disabilities to interact with computers and digital devices. We understand that there's no one-size-fits-all solution for differently abled individuals, which is why we offer customizable modules that can be tailored to specific needs and abilities.

## 🎯 Mission

Our mission is to break down digital barriers and provide inclusive technology solutions that enable people with various disabilities to control computers and devices independently, enhancing their digital accessibility and quality of life.

## 🛠️ Project Components

### 1. **Website Prototype** (`Website/`)
A user-friendly e-commerce platform that helps users find the perfect accessibility solution for their specific needs.

**Features:**
- **Product Catalog**: Browse our range of accessibility modules
- **Survey Integration**: Help users identify the best solution for their disability
- **Responsive Design**: Accessible across all devices

### 2. **Arduino-Based Joypad Controller** (`Arduino Code/`)
A Bluetooth-enabled joystick controller designed specifically for people with cerebral palsy and motor control challenges.

**Key Features:**
- **Bluetooth Connectivity**: Wireless connection to computers and devices
- **Precision Control**: High-sensitivity joystick with customizable deadzone
- **Integrated Buttons**: Built-in left-click functionality
- **Customizable Sensitivity**: Adjustable movement range and responsiveness
- **Calibration System**: Easy setup and calibration for individual needs

**Technical Specifications:**
- Uses ESP32 with BLE (Bluetooth Low Energy) mouse functionality
- Analog joystick with push-button integration
- Configurable sensitivity and deadzone settings
- Real-time cursor movement mapping

### 3. **Eye Tracking Software** (`Software Code/eye-tracker.py`)
Advanced eye-tracking solution for hands-free computer control.

**Features:**
- **Real-time Eye Detection**: Uses MediaPipe for accurate eye landmark detection
- **Cursor Control**: Move mouse cursor with eye movements
- **Click Detection**: Automatic clicking when eyes are closed
- **Cross-platform**: Works on Windows, macOS, and Linux
- **Camera Integration**: Uses standard webcams for accessibility

**How it Works:**
- Tracks 474-478 facial landmarks for precise eye movement detection
- Maps eye position to screen coordinates
- Detects eye closure for click actions
- Provides visual feedback with on-screen indicators

### 4. **Hand Gesture Recognition** (`Software Code/hand-gesture-tracker.py`)
Customizable hand gesture control system for various computer functions.

**Features:**
- **Volume Control**: Adjust system volume using thumb and index finger distance
- **Real-time Processing**: High FPS hand tracking
- **Customizable Gestures**: Framework for adding new gesture controls
- **Visual Feedback**: On-screen volume bar and percentage display
- **Windows Integration**: Direct system volume control

**Gesture Library:**
- **Volume Control**: Pinch gesture between thumb and index finger
- **Extensible Framework**: Easy to add new gestures for different functions

## 🎯 Target Users

### People with Cerebral Palsy
- **Solution**: Joystick controller with customizable sensitivity
- **Benefits**: Precise cursor control, reduced tremors, ergonomic design

### People with Limited Hand Mobility
- **Solution**: Eye tracking software
- **Benefits**: Hands-free operation, natural interaction, high accuracy

### People with Various Motor Disabilities
- **Solution**: Customizable hand gestures
- **Benefits**: Personalized control schemes, adaptable to individual abilities

### General Accessibility Needs
- **Solution**: Combination of modules based on individual assessment
- **Benefits**: Tailored solutions, comprehensive support

## 🚀 Getting Started

### Prerequisites
- Python 3.7+ (for software components)
- Arduino IDE (for hardware programming)
- Webcam (for eye tracking and gesture recognition)
- ESP32 development board (for joystick controller)

### Installation

#### Eye Tracker Setup
```bash
cd "Software Code"
pip install opencv-python mediapipe pyautogui
python eye-tracker.py
```

#### Hand Gesture Tracker Setup
```bash
cd "Software Code"
pip install opencv-python mediapipe pycaw comtypes numpy
python hand-gesture-tracker.py
```

#### Arduino Joystick Setup
1. Open `Arduino Code/joypad_controller.ino` in Arduino IDE
2. Install required libraries:
   - BleMouse library
3. Upload to ESP32 board
4. Connect joystick to specified pins

#### Website Setup
1. Open `Website/index.html` in a web browser
2. No additional setup required - static website

## 🔧 Customization

### Adding New Gestures
The hand gesture tracker can be extended with new gestures by:
1. Identifying new hand landmark combinations
2. Adding gesture detection logic
3. Mapping to desired computer functions

### Adjusting Sensitivity
- **Eye Tracker**: Modify landmark detection thresholds
- **Joystick**: Adjust `sensitivity` and `deadzone` variables
- **Hand Gestures**: Calibrate distance ranges for volume control

## 📊 Survey and Feedback

We include a survey system to:
- Help users identify the best solution for their needs
- Gather feedback for product improvement
- Understand user requirements better
- Provide personalized recommendations

## 🤝 Contributing

We welcome contributions to improve accessibility solutions:
1. Fork the repository
2. Create a feature branch
3. Make your improvements
4. Submit a pull request

## 📞 Support

For technical support or customization requests:
- Create an issue in the repository
- Contact our support team
- Visit our website for product information

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- MediaPipe for computer vision capabilities
- Arduino community for hardware support
- OpenCV for image processing
- All users and testers who provided valuable feedback

---

**Control Mate** - Empowering independence through accessible technology.

*Making technology work for everyone, regardless of ability.* 
