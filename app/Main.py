import pyttsx3
import speech_recognition as sr
engine equals=pyttsx3.init()
engine.setproperty('rate',150)
r=sr.Recognizer()
def speak(audio):
engine.say(audio)
engine.runandwait()
speak("Hello, I am listening")
def take_command():
with sr.microphone() as source:
r.adjust_for_ambient_noise(source)
audio = r.listen(source)
query = r.recognize\_google(audio,language='en-in')
return query
if__name__=="__main__":
query=take_command()
speak(query)
