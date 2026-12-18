# Table of contents:
- [Sound Of Atoms](#sound-of-atoms)  
- [Tweet format](#tweet-format)
- [How to use](#how-to-use)

<a name="headers"/>

## Thank You Wikipedia:


## Tweet format:
We follow the below format:

```
Song Title - Artist Name

#genre

Spotify Link
```


## How to use:
You'll need to install two python packages from pip:

```
pip install python-twitter apscheduler spotipy
```

create a config file with these fields,

```
consumer_key=
consumer_secret=
access_token_key=
access_token_secret=
post_delay_in_minutes=
spotify_client_id=
spotify_client_secret=
```

Now you satisfy the requirements, you need to set up the API keys, and the time delay. Generate the API keys
from twitter and put them in their corresponding places in the config. Also, choose a time delay.

## Credits:
- Programmed by [TheAbbie](https://theabbie.github.io/) 🇮🇳
- Original idea by and maintainer of this repository [Floydimus](https://www.prismo.net/)
