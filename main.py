# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2018 to 2026 TheAbbie, Jacob Garby and Floydimus. Credit term: see NOTICE.md

import twitter, urllib.request, json, time, sys, os.path, random
from apscheduler.schedulers.blocking import BlockingScheduler
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials

sched = BlockingScheduler()

# Template for tweet
tweet_template = '''
{} - {}

#{}

{}
'''

POST_DELAY_MINUTES = 1

queries = ['%'+letter+'%' for letter in 'abcdefghijklmnopqrstuvwxyz']

genres = [
    "acoustic",
    "afrobeat",
    "alt-rock",
    "alternative",
    "ambient",
    "anime",
    "black-metal",
    "bluegrass",
    "blues",
    "bossanova",
    "brazil",
    "breakbeat",
    "british",
    "cantopop",
    "chicago-house",
    "children",
    "chill",
    "classical",
    "club",
    "comedy",
    "country",
    "dance",
    "dancehall",
    "death-metal",
    "deep-house",
    "detroit-techno",
    "disco",
    "disney",
    "drum-and-bass",
    "dub",
    "dubstep",
    "edm",
    "electro",
    "electronic",
    "emo",
    "folk",
    "forro",
    "french",
    "funk",
    "garage",
    "german",
    "gospel",
    "goth",
    "grindcore",
    "groove",
    "grunge",
    "guitar",
    "happy",
    "hard-rock",
    "hardcore",
    "hardstyle",
    "heavy-metal",
    "hip-hop",
    "holidays",
    "honky-tonk",
    "house",
    "idm",
    "indian",
    "indie",
    "indie-pop",
    "industrial",
    "iranian",
    "j-dance",
    "j-idol",
    "j-pop",
    "j-rock",
    "jazz",
    "k-pop",
    "kids",
    "latin",
    "latino",
    "malay",
    "mandopop",
    "metal",
    "metal-misc",
    "metalcore",
    "minimal-techno",
    "movies",
    "mpb",
    "new-age",
    "new-release",
    "opera",
    "pagode",
    "party",
    "philippines-opm",
    "piano",
    "pop",
    "pop-film",
    "post-dubstep",
    "power-pop",
    "progressive-house",
    "psych-rock",
    "punk",
    "punk-rock",
    "r-n-b",
    "rainy-day",
    "reggae",
    "reggaeton",
    "road-trip",
    "rock",
    "rock-n-roll",
    "rockabilly",
    "romance",
    "sad",
    "salsa",
    "samba",
    "sertanejo",
    "show-tunes",
    "singer-songwriter",
    "ska",
    "sleep",
    "songwriter",
    "soul",
    "soundtracks",
    "spanish",
    "study",
    "summer",
    "swedish",
    "synth-pop",
    "tango",
    "techno",
    "trance",
    "trip-hop",
    "turkish",
    "work-out",
    "world-music"
]

# Read the config file
configfile = open("config", "r")
config = configfile.readlines()

for ln in config:
    if len(ln.split("=")) != 2:
        print("Error in config file - there were an incorrect amount of things in this line:")
        print("\t" + ln)
        print("Lines must be in the format:")
        print("\t<key>=<value>")
        print("Exiting.")
        sys.exit()

config = [s.split("=")[1].rstrip() for s in config]

def get_random_song():
    sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(client_id=config[5], client_secret=config[6]))  
    offset = random.randint(0,100)
    query = random.choice(queries)
    genre = random.choice(genres)
    query += " genre:" + genre
    results = sp.search(q=query, limit=1, offset=offset)
    track = results["tracks"]["items"][0]
    track["genre"] = genre
    return track

song = get_random_song()

api = twitter.Api(
    consumer_key        =config[0],
    consumer_secret     =config[1],
    access_token_key    =config[2],
    access_token_secret =config[3]
)

@sched.scheduled_job('interval', minutes=POST_DELAY_MINUTES)
def dopost(dummy=True):
    song = get_random_song()
    tweet_content = tweet_template.format(song["name"], song["artists"][0]["name"], song["genre"], song["external_urls"]["spotify"])
    if (not dummy):
        try:
            api.PostUpdate(tweet_content)
        except twitter.error.TwitterError:
            print("Could not authenticate this twitter user. Double check your keys.")
            print("Exiting")
            sys.exit()
    else:
        print(tweet_content)
    print("Post good")
    
if __name__ == "__main__":
    sched.start()