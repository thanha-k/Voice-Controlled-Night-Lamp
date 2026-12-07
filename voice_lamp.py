import sounddevice as sd
import json
from vosk import Model, KaldiRecognizer
from gpiozero import PWMLED
red = PWMLED(17, active_high=False)
green = PWMLED(27, active_high=False)
blue = PWMLED(22, active_high=False)

model = Model("/home/thanhak/vosk-model-small-en-us-0.15")
recognizer = KaldiRecognizer(model, 44100)

def turn_off():
    red.off()
    green.off()
    blue.off()

def turn_on():
    red.on()
    green.on()
    blue.on()

def set_color(color):
    turn_off()

    if color == "red":
        red.on()
    elif color == "green":
        green.on()
    elif color == "blue":
        blue.on()

print("Voice-controlled RGB lamp ready!")
print("Say: Turn on, Turn off, Red, Green or Blue.")
print("Press Ctrl+C to stop.")

try:
    while True:
        audio = sd.rec(
            16000,
            samplerate=44100,
            channels=1,
            dtype="int16",
            device=0
        )
        sd.wait()

        if recognizer.AcceptWaveform(audio.tobytes()):
            result = json.loads(recognizer.Result())
            command = result["text"].lower()

            print("You said:", command)

            if "turn on" in command or command == "on":
                turn_on()
                print("Lamp ON")

            elif "turn off" in command or command == "off":
                turn_off()
                print("Lamp OFF")

            elif "red" in command:
                set_color("red")
                print("Red light ON")

            elif "green" in command:
                set_color("green")
                print("Green light ON")

            elif "blue" in command:
                set_color("blue")
                print("Blue light ON")

except KeyboardInterrupt:
    print("Voice assistant stopped.")

finally:
    turn_off()
    red.close()
    green.close()
    blue.close()