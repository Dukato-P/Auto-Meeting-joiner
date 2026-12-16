# Auto-Meeting-joiner

A Python automation script that automatically opens, joins, and leaves scheduled Microsoft Teams meetings at set days and times using Playwright, PyAutoGUI, and EasyOCR.

## Features
- **Scheduled Joining:** Monitors the current day and time and triggers 5 minutes before the meeting starts.
- **Automated UI Navigation:** Launches the Teams desktop app via Chromium and uses OCR (Optical Character Recognition) to locate and click **Join now**.
- **Auto-Leave:** Automatically clicks **Leave** once the specified meeting duration has elapsed.

## Prerequisites
- Microsoft Teams desktop application installed and signed in
- Python (used version 3.12 for easyocr)

##Required Libraries Installation
playwright
pyautogui
easyocr
numpy


