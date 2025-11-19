import speech_recognition as sr
import os
import openai
import webbrowser as wb
import win32com.client as w32
import time
from customtkinter import * 
from PIL import Image
from googlesearch import search
from bs4 import BeautifulSoup
import requests
import pyttsx3
import wikipediaapi as wiki
from datetime import datetime
import random
wik_eng=wiki.Wikipedia(user_agent="RockyTalkie",language="en")


def user_chat(text):
    cust_font=CTkFont(family="Segoe UI",size=15,weight='bold')
    chat_frm=CTkFrame(frame,fg_color="#3660ad")
    cht_lab=CTkLabel(chat_frm,text=text,anchor='e',wraplength=250,font=cust_font)
    cht_lab.pack(side=RIGHT,padx=15)
    chat_frm.pack(fill=BOTH,expand=True,padx=20,pady=4,ipadx=30,ipady=10)
    frame.update_idletasks()

count=0


def bot_chat(text):
        cust_font=CTkFont(family="Segoe UI",size=15,weight='bold')
        chat_frm=CTkFrame(frame,fg_color="#142b54")
        cht_lab=CTkLabel(chat_frm,text=text,anchor='w',wraplength=250,font=cust_font)
        cht_lab.pack(side=LEFT,padx=15)
        chat_frm.pack(fill=BOTH,expand=True,padx=20,pady=3,ipadx=30,ipady=10)
        frame.update_idletasks()

def say(text):
    global count
    if count==0:
        bot_chat("Hello! I am Rocky, How Can I help?")
        engine=pyttsx3.init("sapi5")
        voices=engine.getProperty("voices")
        engine.setProperty("voice",voices[1].id)
        engine.setProperty('rate',125)
        engine.say("Hello! I am Rocky, How Can I help?")
        engine.runAndWait()
        
        count+=1
    else:
        bot_chat(text)
        engine=pyttsx3.init("sapi5")
        voices=engine.getProperty("voices")
        engine.setProperty("voice",voices[1].id)
        engine.setProperty('rate',125)
        engine.say(text)
        engine.runAndWait()



def takeCommand():
    r=sr.Recognizer()

    with sr.Microphone() as source:
        say("hm?")
        audio=r.listen(source)
        
        try:
            query=r.recognize_google(audio, language="en-in")
            print(f"User said: {query}")
            return query
        except Exception as e:
            takeCommand()




def search_and_display_image(movie):
    query = movie
    image_url = extract_first_image_url(query)

    if image_url:
        image_label = CTkLabel(frame)
        try:
            response = requests.get(image_url, stream=True, verify=False)
            response.raise_for_status()
            image = Image.open(requests.get(image_url, stream=True,verify=False).raw)
            img_tk = CTkImage(image,size=(image.width,image.height))
            image_label.configure(image=img_tk,text=" ",width=200,height=300)
            image_label.pack(pady=20)
        except requests.exceptions.RequestException as e:
            print(f"Error fetching image: {e}")
        except Exception as e:
            print(f"Error processing image: {e}")
    else:
        image_label = CTkLabel(frame)
        image_label.configure(text="No image found")
        image_label.place(x=150,y=50)



def extract_first_image_url(query):
    search_results = list(search(query+" google movies", num_results=1))
    
    if search_results:
        webpage_url = search_results[0]
        try:
            response = requests.get(webpage_url)
            response.raise_for_status()  

            soup = BeautifulSoup(response.text, 'html.parser')
            img_tags = soup.find_all('img')
            if img_tags:
                first_img_url = img_tags[2].get('src')
                return first_img_url

        except requests.exceptions.RequestException as e:
            print(f"Error fetching Image: {e}")
    return None



def movie_search(movie,x):
    but2=CTkButton(frame,text="Play Now")

    def url_open():
        but2.destroy()
        say(f"Now Playing, {movie}")
        wb.open(final)

    sites=["JioCinema","Netflix","Hotstar","Apple"]
    final=None
    site=None
    say(f"Searching for {movie} on the Internet")
    srch=list(search("watch "+movie,5,lang="en",proxy="www.google.co.in"))
    for i in srch:
        for j in sites:
            if j.lower() in str(i).split("."):
                site=j
                final=i
                break
            else:
                pass
        if site:
            break
    

    if final:
        search_and_display_image(movie)
        but2.configure(command=url_open)
        but2.pack(pady=10)

    else:
        n=0
        srch_prime=list(search(movie+" prime",1,lang='en',proxy='www.google.co.in'))
        for i in srch_prime:
            if "primevideo" in str(i).split("."):
                final=i
        
        if final:
            search_and_display_image(movie)
            but2.configure(command=url_open)
            but2.pack(pady=10)
        
        else:
            say("Sorry! No results found")
        
    



def timer(t):
    frm=CTkFrame(root,width=200,height=75)

    if t >= 0:
        mins, secs = divmod(t, 60)
        timer = '{:02d}:{:02d}'.format(mins, secs)
        #label.config(text=timer)
        root.after(1000, timer, t-1)
    else:
        #label.config(text="Time's up!")
        pass


def list_shower(item_list,name):
    def url_open(url):
        say(f"Opening {name}")
        wb.open(url)
    
    def on_enter(event,title):
        event.configure(text=title)

    def on_leave(event,url):
        event.configure(text=url)

    for i in range(len(item_list)):
        page = requests.get(item_list[i])
        soup = BeautifulSoup(page.text, 'html.parser')
        title = soup.title.string if soup.title else "No title available"
        link_but=CTkButton(frame,font=("segoe ui light",18),width=360,height=50,hover=True,hover_color="green")
        link_but.bind("<Enter>", lambda event, button=link_but, hover_text=item_list[i]: on_enter(button, hover_text))
        link_but.bind("<Leave>", lambda event, button=link_but, default_text=title : on_leave(button, default_text))
        link_but.configure(command=lambda url=item_list[i]: url_open(url))
        link_but.configure(text=title,width=50)
        link_but.pack(padx=10,pady=2,fill="both",expand=True)
        time.sleep(0.05)
    say(f"Here are some results.")
        
        



def search_and_open_app(app_name):
    if app_name.lower() == 'microsoft store':
        os.system("start ms-windows-store:")
        return

    app_path = None
    for root,dirs,files in os.walk(r"C:\Users\siddh\AppData\Roaming\Microsoft\Windows\Start Menu\Programs"):
        for file in files:
            if app_name.lower() in file.lower():
                app_path=os.path.join(root,file)
            if app_path:
                break
    else:
    
        for root, dirs, files in (os.walk("C:\\") or os.walk("D:\\")):
            for file in files:
                if app_name.lower()+".exe" in file.lower():
                    app_path = os.path.join(root, file)
                    break
            if app_path:
                break

    if app_path:
        say(f"Opening {str(app_name).capitalize()}")
        os.startfile(app_path)
    else:
        app=str(app_name).split(".")
        chrome_shortcut_path = os.path.join(os.environ['APPDATA'], r'Microsoft\Windows\Start Menu\Programs\Chrome Apps')
        installed_apps={}
        for shortcut in os.listdir(chrome_shortcut_path):
            if shortcut.endswith('.lnk'):
                shortcut_path = os.path.join(chrome_shortcut_path, shortcut)
                app_name = os.path.splitext(shortcut)[0]
                installed_apps[app_name] = shortcut_path
        if app[0].capitalize() in installed_apps:
            say(f"Opening {app[0]}")
            os.startfile(installed_apps[str(app[0].capitalize())])
        else:
            say(f"Searching for {app[0]} on the Internet.")
            res=set(search(app[0],num_results=5))
            res=list(res)
            list_shower(res,app[0])






def play_song(qry):
    itunes = w32.Dispatch("iTunes.Application")
    library = itunes.LibraryPlaylist
    tracks = library.Search(qry, 1)

    if tracks.Count > 0:
        track = tracks.Item(1)
        artist=track.Artist
        say(f"Now Playing {track.Name} by {artist}")
        track.Play()
        

    else:
        say(f"Sorry! I can't find song named {qry} in you library.")


def stop_song():
    itunes = w32.Dispatch("iTunes.Application")
    itunes.Stop()

def chat(qry):
    openai.api_key = API_KEY
    response = openai.ChatCompletion.create(
        model="gpt-5-nano",
        messages=[{'role':"system",'content':"You are RockyTalkie, a helpful assistant that responds creatively and kindly. RockyTalkie can speak and sing also. RockyTalkie responds smartly and can crack jokes on user also sometimes."},{"role":"user","content":qry,'name':'Siddharth'}],
        max_tokens=256,
    )

    print(response.choices[0].message.content)
    say(str(response.choices[0].message.content).strip())
    return(response.choices[0].message.content)

 
def time_format_for_location(utc_with_tz):
    local_time = datetime.utcfromtimestamp(utc_with_tz)
    return local_time.time()

def get_weather(city):
    global font_col
    api_key = "d7c3ff2e5c8656ae1dfefce936363eac"
    weather_link=f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
    res=requests.get(weather_link)
    weather_dic=res.json()
    print(weather_dic)
    if weather_dic['cod']==200:
        temperature=str(int(weather_dic['main']['temp']-273.15))
        temp_min=str(int(weather_dic['main']['temp_min']-273.15))
        temp_max=str(int(weather_dic['main']['temp_max']-273.15))
        weather=str(weather_dic['weather'][0]['main'])
        pressure = weather_dic['main']['pressure']
        humidity = weather_dic['main']['humidity']
        wind_speed = weather_dic['wind']['speed'] * 3.6
        sunrise = weather_dic['sys']['sunrise']
        sunset = weather_dic['sys']['sunset']
        timezone = weather_dic['timezone']
        cloudy = weather_dic['clouds']['all']
        description = weather_dic['weather'][0]['description']
        sunrise_time = time_format_for_location(sunrise + timezone)
        sunset_time = time_format_for_location(sunset + timezone)
    lat=weather_dic["coord"]['lat']
    lon=weather_dic["coord"]['lon']
    poll_link=f"http://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={api_key}"
    poll_dic=requests.get(poll_link).json()
    aqi=poll_dic['list'][0]['main']['aqi']
    air_quality={1:"Good",2:"Fair",3:"Moderate",4:"Poor",5:"Severe"}
    print(air_quality[int(aqi)])
    print(poll_dic)
    #weather_frame=CTkFrame(frame,width=250,height=150)
    rightnow=datetime.now().strftime("%I:%M %p")
    fg_col="#ab6f00"
    min_max_temp=f"{temp_max}/{temp_min}°C"
    weather_frame=CTkFrame(frame,width=250,height=200)
    weather_frame.pack(expand=True,fill=BOTH,pady=10)
    innerframe=CTkFrame(weather_frame,width=240,height=150,fg_color=fg_col)
    innerframe.pack(side=LEFT)
    city_frm=CTkFrame(innerframe,height=70,width=200)
    #city_frm.place(x=100,y=60)
    print(str(city).capitalize())
    city_lab=CTkLabel(innerframe,text=city.title(), font=CTkFont("Segoe UI Bold",size=30,underline=True)).place(x=10,y=10)
    temp_lab=CTkLabel(innerframe,text=temperature, font=CTkFont("Segoe UI Bold",size=42)).place(x=10+100,y=10+40)
    c=CTkLabel(innerframe,text="°C", font=CTkFont("Segoe UI",size=30)).place(x=70+100,y=20+40)
    feels=CTkLabel(innerframe,text=weather.capitalize(),font=CTkFont("Segoe UI Semibold",size=18)).place(x=15,y=72)
    aqi_lab=CTkLabel(innerframe,text=f"AQI   -   {air_quality[int(aqi)]}",font=CTkFont("Segoe UI Semibold",size=23)).place(x=10,y=110)
    say(f"Its currently {weather} and {temperature} °C in {city.title()}. The Air Quality Index is {air_quality[int(aqi)]}")
    #max_min=CTkLabel(innerframe,text=min_max_temp,font=CTkFont("Segoe UI",size=18)).place(x=10,y=60)






def speaking_time():
    x=1
    n=1
    
    while n==1:
        stop_list=["nothing","stop",'shut up']
        print("Listening...")
        voice = takeCommand().lower()
        #voice=input()
        user_chat(voice)
        for i in stop_list:
            if i in voice.lower():
                say("OK")
                n=0
       
        if "song" in voice:
            song_req = voice.lower().split("song")
            song_name = f'{song_req[1]}'
            itunes = w32.Dispatch("iTunes.Application")  
            os.startfile("C:\Program Files\WindowsApps\AppleInc.iTunes_12131.3.2010.0_x64__nzyj5cx40ttqa\iTunes.exe")
            time.sleep(7)
            play_song(qry=song_name)
            while True:
                itunes = w32.Dispatch("iTunes.Application") 
                status = itunes.PlayerState
                if status == 1: 
                    time.sleep(1)
                else:
                    break
            stop_song()
            n=0
        elif ("show" in voice) or ("movie" in voice):
            if "show" in voice:
                movie=voice.split("show")[1]
                
            elif "movie" in voice:
                movie=voice.split("movie")[1]
            if movie=="" or movie==" ":
                say("I didn't get that! can you say again?")
                movie=takeCommand().lower()
            movie_search(movie,x)
            n=0
        elif "open" in voice:
            app_to_open = voice.lower().split('open ')[1]
            search_and_open_app(app_to_open)
            n=0
        elif "search for" in voice or "search" in voice:
            if "search for" in voice:
                cap_voice=(voice.split("for")[1]).strip()
                print(cap_voice)
            elif "search" in voice:
                cap_voice=(voice.split("search ")[1]).strip()
            page=wik_eng.page(cap_voice.capitalize())
            if page.exists():
                txt=CTkTextbox(frame,width=440,height=550,font=("Times New Roman",13))
                CTkLabel(frame,text=page.title,font=("Times New Roman",20,"bold") ,anchor="center").pack(padx=10,pady=15,fill="both")
                txt.insert(0.0,text=page.summary)
                txt.configure(state='disabled')
                txt.pack(padx=10,pady=15,side='left')
                say(f"Here's what I found about {cap_voice}")
                n=0          
            else:
                wb.open(f"https://www.google.com/search?q={cap_voice}")
            n=0
        elif "weather" in voice:
            city=voice.split("for")[1] if "for " in voice else voice.split("in ")[1] if "in " in voice else voice.split("of ")[1] if "of " in voice else voice.split("weather")[1]
            print(city)
            get_weather(city.strip().title())
            n=0
        elif 'time' in voice.lower():
            rightnow=datetime.now().strftime("%I:%M %p")
            say(f"Its currently {rightnow} Right Now!")
            n=0
        else:
            chat(voice)
            n=0

        
root=CTk()
root.geometry("500x900+700+70")
root.title("RockyTalkie")
root.iconbitmap(r"D:\Codes\AIBOT\rockytalkie.ico")
root.maxsize(width=500,height=900)
root.minsize(500,900)
main_img=CTkImage(Image.open(r"D:\Codes\AIBOT\rockytalkie.png"),size=(70,70))
top_frame=CTkFrame(root,height=90,fg_color="#042740")
top_frame.pack(fill=BOTH,expand=True,padx=10,pady=10)
main_lab=CTkLabel(top_frame,image=main_img,text=" ").pack(side=LEFT,padx=15)
main_text=CTkLabel(top_frame,text="RockyTalkie",font=CTkFont("Impact",size=36)).pack(pady=15)
frame=CTkScrollableFrame(root,width=460,height=700)
frame.pack(padx=20,pady=15,fill="both",expand=True)
Listen_but=CTkButton(root,text="Start Listening..",command=speaking_time)
Listen_but.pack(fill="both",padx=20,pady=5)
root.mainloop()