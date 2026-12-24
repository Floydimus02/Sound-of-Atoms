# Sound of Atoms

A bot that finds a random song on Spotify and tweets it with its genre and a link.

<p>
  <a href="https://github.com/Floydimus02/Sound-of-Atoms/stargazers"><img src="https://img.shields.io/github/stars/Floydimus02/Sound-of-Atoms?style=social" alt="GitHub stars"></a>
  <a href="https://github.com/Floydimus02/Sound-of-Atoms/forks"><img src="https://img.shields.io/github/forks/Floydimus02/Sound-of-Atoms?style=social" alt="GitHub forks"></a>
</p>

<p>
  <a href="https://github.com/Floydimus02/Sound-of-Atoms#status"><img src="https://img.shields.io/badge/Status-Discontinued-BDB2FF" alt="Status: Discontinued"></a>
  <a href="https://github.com/Floydimus02/Sound-of-Atoms#get-started"><img src="https://img.shields.io/badge/Runs%20on-Python-FFC6FF" alt="Runs on Python"></a>
  <a href="https://www.gnu.org/licenses/agpl-3.0.html"><img src="https://img.shields.io/badge/Licence-AGPL--3.0-9BF6FF" alt="Licence: AGPL-3.0"></a>
  <a href="https://github.com/Floydimus02/Sound-of-Atoms"><img src="https://img.shields.io/badge/Free-Open%20source-CAFFBF" alt="Free and open source"></a>
</p>

## When did a song last surprise you?

You press play and get what you played last week. The app has learnt your taste, so it keeps handing it back to you.

Somewhere in there is Swedish pop, honky-tonk, and a forró track you'd love. Nobody's going to recommend it to you.

## I'm Sound of Atoms.

I don't know what you like, and I don't ask. I pick a letter, a genre and a number at random, and tweet whatever song turns up.

It might be terrible. It might be your next favourite. Find out at [@SoundOfAtoms](https://x.com/SoundOfAtoms)

## What a tweet looks like

```
Song Title - Artist Name

#genre

Spotify Link
```

## Everything I do

| Step | What happens |
|---|---|
| Pick a genre | One of 126 genres, from acoustic to world-music |
| Pick a song | I search Spotify for a random letter in that genre, and take one result from the first hundred or so |
| Write | I put the title, first artist, genre and link into the format above |
| Post | I print it. Switch off test mode and I tweet it (step 5 below) |
| Wait | One minute, then I start again |

## Status

**Discontinued.** My code was last changed in 2021. It stays here for anyone who wants to use it.

X, formerly Twitter, has since changed how bots post:

- **It costs money.** New developers pay per post, and more for a post with a link. See [X's pricing](https://docs.x.com/x-api/getting-started/pricing).
- **The address has moved.** I post through the old v1.1 address. X has replaced it with [v2](https://docs.x.com/x-api/posts/manage-tweets/migrate/overview), so expect to swap `api.PostUpdate` in `main.py` for a v2 call.

Spotify has changed too. Since [February 2026](https://developer.spotify.com/documentation/web-api/tutorials/february-2026-migration-guide), the owner of a hobby app needs a Spotify Premium account.

## Get started

You need Python, an X developer account and a Spotify developer account.

**What's inside**

```
Sound-of-Atoms/
├── main.py         The whole bot
├── Pipfile         The packages it needs
├── Pipfile.lock
├── Procfile        Starts the bot on hosts such as Heroku
├── LICENSES/       The earlier licence
├── NOTICE.md       Who made it, how to credit it and what is covered
└── LICENSE
```

**1. Download it and install three packages**

```
git clone https://github.com/Floydimus02/Sound-of-Atoms.git
cd Sound-of-Atoms
pip install python-twitter apscheduler spotipy
```

**2. Get your keys**

1. Create an app in the [X developer console](https://console.x.com) and copy its four keys.
2. Create an app in the [Spotify developer dashboard](https://developer.spotify.com/dashboard) and copy its client ID and secret.

**3. Create the config**

Make a file called `config`, with no extension, beside `main.py`:

```
consumer_key=
consumer_secret=
access_token_key=
access_token_secret=
post_delay_in_minutes=
spotify_client_id=
spotify_client_secret=
```

I read the lines by position, so keep all seven in this order. Each line needs exactly one `=`, with no blank lines.

**4. Try me**

```
python main.py
```

I start in test mode: a song prints on your screen every minute, and nothing is tweeted.

**5. Go live**

In `main.py`, change `def dopost(dummy=True):` to `def dopost(dummy=False):` and start me again. Set a longer wait first (below), because one tweet a minute adds up to 1,440 a day.

## Make it yours

| To | Change |
|---|---|
| Set the wait between songs | `POST_DELAY_MINUTES` in `main.py`. I don't use the `post_delay_in_minutes` line in `config`, though it has to be there |
| Add or drop genres | The `genres` list in `main.py` |
| Reword the tweet | `tweet_template` in `main.py` |

Keep `config` to yourself. It holds your keys, and Git is set to ignore it.

## Credits

### People

| Who | What they did | Licence of their work |
|---|---|---|
| [TheAbbie](https://theabbie.github.io/) | Programming | [AGPL-3.0](https://www.gnu.org/licenses/agpl-3.0.html) |
| [Jacob Garby](https://github.com/j4cobgarby) | Code reused from [Thank You Wikipedia](https://github.com/Floydimus02/Thank-You-Wikipedia) | [AGPL-3.0](https://www.gnu.org/licenses/agpl-3.0.html) |
| [Floydimus](https://butwhy.wtf/) | Original idea and maintenance | [AGPL-3.0](https://www.gnu.org/licenses/agpl-3.0.html) |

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

Copyright (C) 2018 to 2026 [TheAbbie](https://theabbie.github.io/), [Jacob Garby](https://github.com/j4cobgarby) and [Floydimus](https://butwhy.wtf/).

**You can** use, study, change, share and sell Sound of Atoms.

**You must**, if you share it or host a modified version for others:

- offer the full source under the same licence
- keep the credit to TheAbbie, Jacob Garby and [Floydimus](https://butwhy.wtf/) in the code
- say what you changed

**Third-party parts** keep their own licences, listed under [Credits](#credits).

**Contributions** are welcome, and are accepted under the same licence.

**No warranty.** See [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md) for the full terms.
