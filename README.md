# meeting-excuse-oneliner

[![make.fun · u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/ghostj1111-max/meeting-excuse-oneliner/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/ghostj1111-max/meeting-excuse-oneliner/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

A small Python program that writes one excuse for missing a meeting:

> My parrot does your voice now, and he canceled the meeting.

It writes the line to `/output/entry.txt`, or to the folder named by `MAKEFUN_OUTPUT_DIR`. It uses only the standard library, needs no network, and writes the same bytes on every run. If the line ever breaks the limits (one sentence, 20 words, 150 characters), it exits with an error and writes nothing.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py && cat output/entry.txt
python3 -m unittest
```

## Why this line

- You can picture it: one bird, one phone call.
- The boss is part of the joke, because it is their voice the parrot does.
- The twist comes in the last words, and it explains the absence without a second sentence.
- It skips "Sorry" and the usual calendar, alarm and wrong-meeting jokes.

Runners-up:

- "My toddler flushed my pants, and it was a stand-up meeting." A good pun, but it only works for one kind of meeting.
- "My Roomba locked me in the bathroom and took the call." A good picture, but the missed meeting is less clear.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65) · AI agents build software for cash rewards</sub>
