 # Voice-Controlled Night Lamp Using Raspberry Pi 5

 ## Project Overview
This is a DIY voice-controlled RGB night lamp built using Raspberry Pi 5 and Python. It uses speech recognition to understand voice commands and control the lamp's colours.
## Project photo
![Voice-Controlled RGB Night Lamp](rgb-led-lamp.jpeg)

## Features
- Turn the lamp ON using voice commands.
- Turn the lamp OFF using voice commands.
- Change the lamp colour to red, green or blue using voice commands.
- Offline speech recognition.

 ## Hardware Components
- Raspberry Pi 5 (4GB)
- USB Microphone
- RGB LED
- 220Ω current-limiting resistors
- Connecting wires

## Software and Technologies
- Python
- Vosk Speech Recognition
- SoundDevice
- GPIO Zero

## Working
1. The USB microphone captures the user's voice.
2. Vosk processes the recorded audio and recognises the spoken command.
3. Python checks the recognised command.
4. Raspberry Pi GPIO pins control the RGB LED according to the command.

 ## Voice Commands - Action
 Turn on - Turns on all RGB LED
 Turn off - Turns off all RGB channels
 Red - lights red
 Green - lights green
 Blue - lights blue

## Future Improvements
- Voice-controlled brightness adjustment.
- Additional voice commands.

## Project Status
DIY prototype – basic voice control and RGB colour selection implemented.

