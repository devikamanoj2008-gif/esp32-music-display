import requests
import time

USER = "devikamanoj"
BASE = "https://api.listenbrainz.org/1/user/" + USER

while True:
    data = requests.get(BASE + "/playing-now").json()
    listens = data["payload"]["listens"]
    playing = True
    if not listens:
        data = requests.get(BASE + "/listens?count=1").json()
        listens = data["payload"]["listens"]
        playing = False
    if listens:
        m = listens[0]["track_metadata"]
        status = "Now playing" if playing else "Last played"
        print(status + ":", m["track_name"], "-", m["artist_name"])
    time.sleep(15)
