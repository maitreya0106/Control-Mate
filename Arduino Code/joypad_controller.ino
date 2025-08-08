#include <BleMouse.h>

// Initialize Bluetooth mouse
BleMouse bleMouse;

// Joystick pins
const int vrxPin = 32;  // X-axis of joystick connected to GPIO 36
const int vryPin = 33;  // Y-axis of joystick connected to GPIO 39
const int swPin = 18;   // Push button of joystick connected to GPIO 18

// Calibration values for joystick
int centerValueX = 1850; // Calibrated center value for X-axis
int centerValueY = 2010; // Calibrated center value for Y-axis

// Sensitivity and deadzone settings
int sensitivity = 20;     // Adjust sensitivity for smoother cursor movement
int deadzone = 300;       // Increased deadzone to ignore small movements

// Mapping joystick to mouse movement range
int mapRangeMin = -100;   // Minimum value for cursor movement
int mapRangeMax = 100;    // Maximum value for cursor movement

void setup() {
  Serial.begin(115200);
  
  // Initialize joystick pins
  pinMode(vrxPin, INPUT);
  pinMode(vryPin, INPUT);
  pinMode(swPin, INPUT_PULLUP);

  // Start Bluetooth mouse
  bleMouse.begin();
  
  Serial.println("Bluetooth mouse is starting...");
}

void loop() {
  if (bleMouse.isConnected()) {
    // Read joystick analog values
    int xValue = analogRead(vrxPin);
    int yValue = analogRead(vryPin);
    
    // Debug: Print joystick values
    Serial.print("X-value: ");
    Serial.print(xValue);
    Serial.print(" | Y-value: ");
    Serial.println(yValue);

    // Map the joystick's X and Y values to a mouse movement range
    int deltaX = map(xValue, 0, 4095, mapRangeMin, mapRangeMax);
    int deltaY = map(yValue, 0, 4095, mapRangeMin, mapRangeMax);

    // Apply deadzone to avoid jittery small movements
    if (abs(xValue - centerValueX) < deadzone) {
      deltaX = 0;  // No movement if within deadzone
    }
    if (abs(yValue - centerValueY) < deadzone) {
      deltaY = 0;  // No movement if within deadzone
    }

    // Only move the cursor if there's significant movement
    if (deltaX != 0 || deltaY != 0) {
      Serial.print("Moving mouse: deltaX=");
      Serial.print(deltaX);
      Serial.print(", deltaY=");
      Serial.println(deltaY);

      // Move the mouse
      bleMouse.move(deltaX, deltaY);
    } else {
      // Immediately stop sending movement when joystick is released
      bleMouse.move(0, 0);
    }

    // Check if the joystick button is pressed and simulate a mouse click
    if (digitalRead(swPin) == LOW) {
      bleMouse.click(MOUSE_LEFT);
      Serial.println("Button pressed: Left Click");
      delay(100); // Debounce delay
    }
  } else {
    // Waiting for Bluetooth connection
    Serial.println("Waiting for Bluetooth mouse connection...");
  }

  delay(50); // Delay to reduce polling frequency
}
