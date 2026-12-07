import pyttsx3
import speech_recognition as sr
engine equals=pyttsx3.init()
engine.setproperty('rate',150)
r=sr.Recognizer()
def speak(audio):
engine.say(audio)
engine.runandwait()
speak("Hello, I am listening")
  
