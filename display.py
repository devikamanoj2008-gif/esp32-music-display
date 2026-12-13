import tkinter as tk
import requests

USER = "devikamanoj"
BASE = "https://api.listenbrainz.org/1/user/" + USER


def get_song():
    try:
        data = requests.get(BASE + "/playing-now", timeout=5).json()
        listens = data["payload"]["listens"]
        playing = True
        if not listens:
            data = requests.get(BASE + "/listens?count=1", timeout=5).json()
            listens = data["payload"]["listens"]
            playing = False
        if listens:
            m = listens[0]["track_metadata"]
            return m["track_name"], m["artist_name"], playing
    except Exception as e:
        print("Error:", e)
    return None


def update():
    song = get_song()
    if song:
        name, artist, playing = song
        status_label.config(text="NOW PLAYING" if playing else "LAST PLAYED")
        song_label.config(text=name)
        artist_label.config(text=artist)
    root.after(15000, update)


root = tk.Tk()
root.title("Music Display")
root.geometry("700x300")
root.configure(bg="black")

status_label = tk.Label(root, text="Loading...", fg="gray", bg="black",
                        font=("Arial", 14))
status_label.pack(pady=(40, 10))

song_label = tk.Label(root, text="", fg="white", bg="black",
                      font=("Arial", 32, "bold"), wraplength=650)
song_label.pack()

artist_label = tk.Label(root, text="", fg="red", bg="black",
                        font=("Arial", 20))
artist_label.pack(pady=10)

update()
root.mainloop()
