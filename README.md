<div align="center">

# 🤖 J.A.R.V.I.S

**Just A Rather Very Intelligent System**

*A voice-controlled AI assistant built with Python — talks back, plays music, searches the web, and thinks with Gemini AI.*

<br>

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini_2.5_Flash-4285F4?style=for-the-badge&logo=google&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)

</div>

---

## What is this?

Jarvis is a hands-free Python assistant you talk to — it listens for its name, wakes up, and handles whatever you throw at it. Open a website, play a song from your library, search Google, check the time, or just have a conversation powered by Google Gemini.

Think of it as a lightweight, hackable version of Alexa that runs entirely on your own machine.

---

## Features

| Command | What to say | What happens |
|---|---|---|
| 🌐 Open websites | `"Jarvis, open YouTube"` | Opens the site in your browser |
| 🎵 Play music | `"Jarvis, play Blinding Lights"` | Opens the song on YouTube |
| 🔍 Search Google | `"Jarvis, search Python tutorials"` | Runs a Google search |
| 🕐 Check the time | `"Jarvis, what's the time"` | Tells you the current time |
| 🧠 Ask anything | `"Jarvis, explain recursion"` | Answers via Gemini AI |
| 👋 Exit | `"bye"` or `"exit"` | Shuts down cleanly |

**80+ websites built-in** — YouTube, Gmail, GitHub, Netflix, Instagram, Spotify, Amazon, Flipkart, ChatGPT and more. Full list in `webpage.py`.

**30 songs in the library** — Shape of You, Blinding Lights, Starboy, Enemy, and more. Add your own in `music_lib.py`.

---

## Project Structure

```
jarvis/
│
├── main.py          # Core assistant logic — wake word, commands, AI
├── music_lib.py     # Song name → YouTube URL dictionary
├── webpage.py       # Website name → URL dictionary
└── README.md
```

---

## Getting Started

### 1. Prerequisites

- Python 3.8 or higher
- A working microphone
- A Google Gemini API key (free) — get one at [aistudio.google.com](https://aistudio.google.com/app/apikey)

### 2. Clone the repository

```bash
git clone https://github.com/yourusername/jarvis.git
cd jarvis
```

### 3. Install dependencies

```bash
pip install speechrecognition pyttsx3 google-generativeai pyaudio
```

> **On Linux**, you may need to install PortAudio first:
> ```bash
> sudo apt-get install portaudio19-dev python3-pyaudio
> ```

> **On macOS**, use Homebrew:
> ```bash
> brew install portaudio
> pip install pyaudio
> ```

### 4. Add your Gemini API key

Open `main.py` and find this line:

```python
client = genai.Client(api_key="YOUR_API_KEY_HERE")
```

Replace `"YOUR_API_KEY_HERE"` with your actual key from Google AI Studio. The key should look like `AIzaSy...`.

### 5. Run it

```bash
python main.py
```

Jarvis will say *"Initialising Jarvis"* and start listening.

---

## How to use it

Once the program is running, Jarvis is **always listening in the background** — but it won't do anything until it hears its name.

Here's the exact flow, every single time:

**Step 1 — Wake it up**
Say `"Jarvis"` out loud. It will respond with *"Jarvis activated"* and immediately start listening for your command.

**Step 2 — Give your command**
Speak your command right after it activates. You have a few seconds. Don't say "Jarvis" again — just the command directly.

**Step 3 — Repeat**
After handling your command, Jarvis goes back to sleep and waits for `"Jarvis"` again. Every new task starts with the wake word.

> ⚠️ **Important:** Each interaction is a two-step process — wake word first, then command. Saying `"Jarvis open YouTube"` all at once won't work. Say `"Jarvis"`, wait for it to activate, then say `"open YouTube"`.

```
[Program starts]
Jarvis → "Initialising Jarvis"

--- Interaction 1 ---
You    → "Jarvis"
Jarvis → "Jarvis activated"   ← now listening for your command
You    → "open github"
Jarvis → "Opening github, Sir"   [GitHub opens in browser]

--- Interaction 2 ---
You    → "Jarvis"
Jarvis → "Jarvis activated"
You    → "play starboy"
Jarvis → "Playing starboy, Sir"   [YouTube opens]

--- Interaction 3 ---
You    → "Jarvis"
Jarvis → "Jarvis activated"
You    → "what is photosynthesis"
Jarvis → [Gemini answers and speaks it aloud]

--- To exit (no wake word needed) ---
You    → "bye"
Jarvis → "Bye bye Sir, shutting down operations"
```

---

## Adding your own content

**New website:** open `webpage.py` and add an entry to the dictionary:
```python
"my college": "https://www.mycollege.edu"
```
Then say *"Jarvis, open my college"*.

**New song:** open `music_lib.py` and add:
```python
"song name": "https://www.youtube.com/watch?v=VIDEO_ID"
```
Then say *"Jarvis, play song name"*.

---

## Troubleshooting

**Microphone not detected**
Make sure your mic is set as the default input device in your OS sound settings. On Linux, check with `arecord -l`.

**`pyaudio` install fails**
Install the binary wheel directly:
```bash
pip install pipwin
pipwin install pyaudio
```

**Gemini returns a 403 error**
Your API key is invalid or hasn't been activated. Keys start with `AIza` — double-check at [aistudio.google.com](https://aistudio.google.com/app/apikey).

**Speech not recognized**
Make sure you have a stable internet connection — Google Speech Recognition requires it. Try speaking clearly and closer to the mic.

---

## Dependencies

| Package | Purpose |
|---|---|
| `speechrecognition` | Converts your voice to text |
| `pyttsx3` | Converts text back to speech (offline) |
| `pyaudio` | Microphone access |
| `google-generativeai` | Gemini AI for open-ended questions |
| `webbrowser` | Opens URLs (built into Python) |

---

## Built by

**Anish** — made this because talking to a computer is just cooler than typing.

---

<div align="center">

*If you found this useful, drop a ⭐ on the repo.*

</div>
