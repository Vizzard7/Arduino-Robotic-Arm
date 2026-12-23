# Arduino Robotic Arm

This project includes a robotic arm controller based on the Arduino platform. The arm servo motors are programmed in C++, which is the main tool for writing programs for Arduino microcontrollers. The robotic arm is controlled through a special interface developed in the Python programming language.

[Demo video](https://github.com/Vizzard7/Arduino-Robotic-Arm/assets/157525015/4e396aba-a000-48e9-ab56-20ed0655ec7e)

## Usage

1. Install PlatformIO in your development environment. For more information, see [PlatformIO](https://platformio.org).
2. Install `pyserial` in your project to communicate with the Arduino. For more information, see [pyserial](https://pypi.org/project/pyserial/).
3. Create a project based on this platform.
4. Connect an Arduino Uno to the computer.
5. Paste the code from `main.cpp`, located in `src`, into the development environment.
6. Create a Python file and paste the interface code into it.
7. View the port to which the Arduino is connected.
8. Insert the port name into the `comPort` variable.
9. Upload the code to the Arduino.
10. Launch the interface to control the servo motors in the robotic arm.
