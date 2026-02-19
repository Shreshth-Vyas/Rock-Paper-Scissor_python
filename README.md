# Rock-Paper-Scissor_python
Rock, Paper and Scissor game built in Python, featuring multiple playstyle including command line interface and voice over mode 
# 🎮 Python Rock, Paper, Scissors

A multi-version Rock, Paper, Scissors game built entirely in Python. This project demonstrates progression from basic command-line logic to an interactive application featuring offline text-to-speech commentary.

## 🚀 Versions & Features

This repository contains three different versions of the game, showcasing different programming concepts and user experiences:

* **Version 1 (Numbers Format):** A streamlined version where the user plays by inputting numeric choices (e.g., 1 for Rock, 2 for Paper, 3 for Scissors).
* **Version 2 (Name Format):** A more natural command-line interface where the user types out their specific choice ("rock", "paper", or "scissor"), featuring string formatting and input validation.
* **Version 3 (Voice Over):** An interactive version that utilizes the `pyttsx3` library to provide real-time, offline audio commentary on the game's outcome.

## 🛠️ Technologies Used
* **Python 3.x**
* **pyttsx3:** Used in Version 3 for offline, cross-platform text-to-speech generation.
* **random module:** Used for the computer's logic and decision-making.

## 💻 How to Run

**1. Clone the repository**
'''bash
git clone https://github.com/Shreshth-Vyas/Rock-Paper-Scissor_python.git
cd rock-paper-scissors-python
**2. Install Dependencies(For Version3 only)**
To run the version3 you need to install the TTS Library 
'''bash
pip install pyttsx3
**3. Run The Game**
Execute the version you want to play in the terminal
'''bash
python "Version3(voice over).py"
