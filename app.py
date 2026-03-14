from flask import Flask, render_template, request, redirect
from urllib.parse import unquote
import os
import random
import subprocess
import threading
import time
import json

app = Flask(__name__)

SOUND_DIR = "sounds"
CONFIG_FILE = "config.json"
FFPLAY = r"C:\ffmpeg\bin\ffplay.exe"

os.makedirs(SOUND_DIR, exist_ok=True)

def load_config():
    if not os.path.exists(CONFIG_FILE):
        return {
            "volume": 70,
            "mode": "random",
            "delay": 20,
            "unit": "sec"
        }
    with open(CONFIG_FILE, "r") as f:
        return json.load(f)

def save_config(cfg):
    with open(CONFIG_FILE, "w") as f:
        json.dump(cfg, f)

cfg = load_config()

volume = cfg["volume"]
mode = cfg["mode"]
delay = cfg["delay"]
unit = cfg["unit"]
seq_index = 0
current_playing = "None"

def get_delay():
    return delay * 60 if unit == "min" else delay

def play_sound(path):
    global current_playing
    current_playing = os.path.basename(path)
    subprocess.run([
        FFPLAY,
        "-nodisp",
        "-autoexit",
        "-volume",
        str(volume),
        path
    ])
    current_playing = "None"

def player_loop():
    global seq_index

    while True:
        files = sorted(os.listdir(SOUND_DIR))

        if files:
            if mode == "random":
                f = random.choice(files)
            else:
                if seq_index >= len(files):
                    seq_index = 0
                f = files[seq_index]
                seq_index += 1

            filepath = os.path.join(SOUND_DIR, f)
            if os.path.exists(filepath):
                play_sound(filepath)

        time.sleep(get_delay())

threading.Thread(target=player_loop, daemon=True).start()

@app.route("/")
def index():
    files = []
    for f in sorted(os.listdir(SOUND_DIR)):
        p = os.path.join(SOUND_DIR, f)
        size = round(os.path.getsize(p) / 1024, 1)
        files.append((f, size))

    return render_template(
        "index.html",
        files=files,
        volume=volume,
        mode=mode,
        delay=delay,
        unit=unit,
        current_playing=current_playing
    )

@app.route("/upload", methods=["POST"])
def upload():
    f = request.files["file"]
    f.save(os.path.join(SOUND_DIR, f.filename))
    return redirect("/")

@app.route("/delete/<path:name>")
def delete(name):
    global seq_index
    filename = unquote(name)
    filepath = os.path.join(SOUND_DIR, filename)

    try:
        if os.path.exists(filepath):
            os.remove(filepath)
        seq_index = 0
    except Exception as e:
        print("Delete error:", e)

    return redirect("/")

@app.route("/play/<path:name>")
def play(name):
    filename = unquote(name)
    filepath = os.path.join(SOUND_DIR, filename)

    if os.path.exists(filepath):
        play_sound(filepath)

    return redirect("/")

@app.route("/settings", methods=["POST"])
def settings():
    global volume, mode, delay, unit, seq_index

    volume = int(request.form["volume"])
    mode = request.form["mode"]
    delay = int(request.form["delay"])
    unit = request.form["unit"]
    seq_index = 0

    save_config({
        "volume": volume,
        "mode": mode,
        "delay": delay,
        "unit": unit
    })

    return redirect("/")

app.run(host="0.0.0.0", port=5000)
