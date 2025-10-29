# Auto Refresh Tool

## Description
The Auto Refresh Tool is a Python-based GUI application that automates periodic browser refreshes and mouse movements. It is designed to simulate user activity by moving the mouse to random positions and refreshing the browser using the `Ctrl+F5` hotkey at user-defined intervals.

## Features
- **Customizable Time Interval**: Set the time interval (in minutes) for browser refreshes.
- **Random Mouse Movements**: Moves the mouse to random positions within a small range to simulate activity.
- **User-Friendly GUI**: Simple and intuitive interface built with `tkinter`.
- **Start/Stop Automation**: Easily start or stop the automation process with a single button.

## Requirements
- Python 3.x
- The following Python libraries:
  - `pyautogui`
  - `tkinter` (comes pre-installed with Python)
  - `threading`
  - `time`
  - `random`

## Installation
1. Clone or download this repository to your local machine.
2. Install the required Python libraries using pip:
   ```bash
   pip install pyautogui
   ```

## Usage
1. Run the script:
   ```bash
   python auto_refresh.py
   ```
2. Enter the desired time interval (in minutes) in the input field.
3. Click the "START" button to begin automation.
4. Click the "STOP" button to stop the automation.

## Creating a Standalone Application
To create a standalone executable for the Auto Refresh Tool, use `pyinstaller`:

1. Install `pyinstaller`:
   ```bash
   pip install pyinstaller
   ```
2. Run the following command to generate the standalone app:
   ```bash
   pyinstaller --onefile --windowed --icon=keyboard_icon.ico auto_refresh.py
   ```
   - `--onefile`: Packages the application into a single executable file.
   - `--windowed`: Ensures no console window appears when running the app.
   - `--icon=keyboard_icon.ico`: Sets the application icon (replace `keyboard_icon.ico` with your icon file).

3. The standalone executable will be located in the `dist` folder.

## Notes
- Ensure the `keyboard_icon.ico` file is in the same directory as the script when creating the standalone app.
- The application is designed for Windows systems.

## Disclaimer
This tool is intended for personal use only. Use it responsibly and ensure compliance with any applicable rules or policies.

