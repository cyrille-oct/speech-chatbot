import speech_recognition as sr

def recognize_speech():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        print("Listening...")

        audio = recognizer.listen(source)

        try:

            text = recognizer.recognize_google(audio)

            return text

        except:

            return "Sorry, I could not understand the audio."