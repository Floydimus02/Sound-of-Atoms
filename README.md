# Table of contents:
- [Sound Of Atoms](#sound-of-atoms)  
- [Tweet format](#tweet-format)
- [How to use](#how-to-use)
- [Credits](#credits)
- [Licence](#licence)

**This project is discontinued.** The code stays here for anyone who wants to use it.

<a name="headers"/>

## Sound Of Atoms:
This Twitter bot, once configured, picks random songs from Spotify and tweets them with their genre and a link to listen.


## Tweet format:
We follow the below format:

```
Song Title - Artist Name

#genre

Spotify Link
```


## How to use:
You'll need to install three python packages from pip:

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

## Credits

### People

| Who | What they did | Licence of their work |
|---|---|---|
| [TheAbbie](https://theabbie.github.io/) | Programming | [AGPL-3.0](https://www.gnu.org/licenses/agpl-3.0.html) |
| [Jacob Garby](https://github.com/j4cobgarby) | Code reused from [Thank You Wikipedia](https://github.com/Floydimus02/Thank-You-Wikipedia) | [AGPL-3.0](https://www.gnu.org/licenses/agpl-3.0.html) |
| [Floydimus](https://www.prismo.net/) | Original idea and maintenance | [AGPL-3.0](https://www.gnu.org/licenses/agpl-3.0.html) |

### Built with

| What | Made by | Licence |
|---|---|---|
| [python-twitter](https://github.com/bear/python-twitter) | The Python-Twitter Developers | [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| [APScheduler](https://github.com/agronholm/apscheduler) | Alex Grönholm | [MIT](https://opensource.org/license/mit) |
| [Spotipy](https://github.com/spotipy-dev/spotipy) | Paul Lamere and contributors | [MIT](https://opensource.org/license/mit) |

### References

| Source | Used for | Licence |
|---|---|---|
| [Spotify Web API](https://developer.spotify.com/documentation/web-api) | Picking a random song | Online service, own terms |

## Licence

[![Licence: AGPL-3.0](https://img.shields.io/badge/Licence-AGPL--3.0-9BF6FF)](https://www.gnu.org/licenses/agpl-3.0.html)

Copyright (C) 2018 to 2026 [TheAbbie](https://theabbie.github.io/), [Jacob Garby](https://github.com/j4cobgarby) and [Floydimus](https://www.prismo.net/).

**You can** use, study, change, share and sell Sound of Atoms.

**You must**, if you share it or host a modified version for others:

- offer the full source under the same licence
- keep the credit to TheAbbie, Jacob Garby and Floydimus in the code
- say what you changed

**Third-party parts** keep their own licences, listed under [Credits](#credits).

**Contributions** are welcome, and are accepted under the same licence.

**No warranty.** See [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md) for the full terms.
