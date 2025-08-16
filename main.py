import pyttsx3
import datetime
import speech_recognition as sr
import pyaudio
import wikipedia
import webbrowser
import os
import pywhatkit as k

def speak(text):
    engine=pyttsx3.init ()
    voices = engine.getProperty('voices')
    (voices[0].id)
    engine.setProperty('voice', voices[0].id)
    engine.say(text)
    engine.runAndWait()
 
def wishme():
    hour=int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("good morning!")

    elif hour>=12 and hour<18:
        speak("good afternoon")
        
    elif hour>18 and hour<12:
        speak("good night")
        
    else:
        speak("good evening")
        
    speak("please tell me may i help you")
    
def takecommand():      
    
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("listening.....")
        r.pause_threshold = 0.8
        audio=r.listen(source)  
    try:
       print("Reconizing....... ")
       query = r.recognize_google(audio,language='en-in')
       print(f"user said..{query}\n")
    except Exception as e:
        print(e)
        
        speak("say that again please again...")
        print("say that again please again...")
        return "none"
    return query


        


def sendemail(to,content):
    pass
    
    
if __name__=="__main__":
    
    
        speak("i am jarvis ")
        wishme()
query=takecommand().lower()



if 'wikipedia' in query:
                speak('searching wikipedia...')
                query=query.replace("wikipedia","")
                results = wikipedia.summary(query,sentences=2)                           
                speak("according to wikipedia")
                print(results)
                speak(results)
                    
elif 'open youtube' in query:
            webbrowser.open("youtube.com")
                
elif 'open google' in query:
            webbrowser.open("google.com")
            
elif 'open w3 school' in query:
            webbrowser.open("w3schools.com")
            
elif 'play music' in query:
           music_dir= 'D:\\om\\om mobile data\\Download\\Seal\\Audio'
           songs=os.listdir(music_dir)
           print(songs)
           os.startfile(os.path.join(music_dir,songs[0]))
            
elif 'live cricket score' in query:
    
    webbrowser.open("cricbuzz.com")
            
elif 'download movies' in query:
    webbrowser.open("vegamovies.com")
            
elif 'open instagram' in query:
    webbrowser.open("https://www.instagram.com/")
            
elif 'connect internet' in query:
            webbrowser.open("http://172.16.16.16:8090")
            
elif 'open google map' in query:
            webbrowser.open("https://www.google.co.in/maps")
            
            
elif 'time' in query:
            current_time=datetime.datetime.now()
            print(current_time)
            speak(f" current time is {current_time}")
            
elif 'open facebook' in query:
            webbrowser.open("https://www.facebook.com")
            
elif 'search on youtube' in query :
            k.playonyt(query)
            
elif 'search on google'  in query:
            webbrowser.open("https://www.google.com/search?q={}".format(query))
    
            
