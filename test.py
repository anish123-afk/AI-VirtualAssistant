import pyttsx3

engine = pyttsx3.init()

def speak(text):
    print("Speaking:", text)
    engine.say(text)
    engine.runAndWait()
    print("Finished speaking")

a = 1

if a == 1:
    print("Inside IF")
    speak("Hello from else block")
    print("Inside ELSE")
    speak("Hello from if block")
else:
    print("Program finished")
