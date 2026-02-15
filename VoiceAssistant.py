
from playsound import playsound
import speech_recognition as srn
from gtts import gTTS
import pyaudio
import random
import os
from selenium import webdriver
from bs4 import BeautifulSoup
import requests

r= srn.Recognizer()
def dubbing(textInput):
    xtts = gTTS(text=textInput,lang="tr")
    file = "dosya"+str(random.randint(0,935465413245313321))+".mp3"
    xtts.save(file)
    playsound(file)
    os.remove(file)

def record():
    with srn.Microphone() as source:
        listen = r.listen(source)
        voice = " "

        try:
            voice=r.recognize_google(listen,language = "tr-TR")
        except srn.UnknownValueError:
            dubbing("anlayamadım")
        return voice
def response(voiceInput):
    if "selam" in voiceInput:
        dubbing("sizede selamlar")
    elif "nasılsın" in voiceInput:
        dubbing("iyiyim siz nasılsınız") 
    elif "video aç" in voiceInput:
        dubbing("ne açmamı istersiniz")
        veri = record()
        dubbing("açılıyor...{}".format(veri))
        url = "https://www.youtube.com/results?search_query={}".format(veri)
        tarayici = webdriver.Edge()
        tarayici.get(url)
    elif "uygulama aç" in voiceInput:
        dubbing("hangi uygulamayı açmamı istersiniz")
        veri = record()
        os.startfile(veri)


while True:   
    ses = record()
    if ses != " ":
        ses = ses.lower()
        response(ses)


