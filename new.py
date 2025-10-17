import speech_recognition as sr 
import pyttsx3
import sys 
rec = sr.Recognizer()

engen = pyttsx3.init()
engen.runAndWait()

with sr.Microphone()as source:
        while True:    
            print("Say something!")
            audio = rec.listen(source)
            text = rec.recognize_google(audio)

            if text in ["hello","hi","hey"]:
                print(engen.say("hello , how can i help you")) 
                
            elif text in ["goodbye", "bye", "see you"]:
                print(engen.say("goodbye , have a nice day"))
                
            elif text in ["how are you", "how is it going"]:
                print(engen.say("i am fine , thank you "))
                
            elif text in ["can you help me", "i need help","help me"]:
                print(engen.say("yes i can , what do you want "))
                
            elif text in "close":
                sys.exit(0)        
            else:
                print("wher are you . not eny woard")    