import webbrowser

def play_song(mood):
    mood = mood.lower()

    songs = {
        "happy": "https://youtu.be/dTjlA5-RtTs?si=VIItSg8Qzo6PUmAh",
        "sad": "https://youtu.be/bLlWrQCCHv0?si=_OCzZG04Hz2zTAVu",
        "angry": "https://youtu.be/jxhixlwNGw4?si=bTyp7yBVs4DhtY53",
        "relaxed": "https://youtu.be/efBqZ4dIXDw?si=-uDTv6x4KwylseF5",
        "romantic":"https://youtu.be/eG5Zx7qq2C4?si=yIDghTylCWyM1yRT",
        
    }

    if mood in songs:
        print("Opening song in browser...")
        webbrowser.open(songs[mood])
    else:
        print("Mood not recognized!")


mood = input("Enter mood: ")
play_song(mood)
