# bird_scaring_device_pi
Bird Scaring Device 
Perfect — let’s do **direct Raspberry Pi 4B deployment** step by step so your bird scaring system becomes standalone 🐦🎵🧠

---

# ✅ Final Goal on Raspberry Pi 4B

Your Pi will:

✔ auto boot on power ON
✔ host local web portal
✔ upload/delete audio
✔ random / sequential play
✔ delay control
✔ mobile access
✔ speaker output

---

# ✅ Hardware Needed

## Raspberry Pi 4B

Raspberry Pi 4 Model B

## MicroSD card

Minimum 16GB

## Audio output options

### Easy method:

Use Pi 3.5mm audio jack

### Better sound:

Use USB sound card
USB External Sound Card Adapter

### For 3W speaker:

Use amplifier:

MAX98357A I2S Audio Amplifier Module

or easier:

PAM8403 Mini Audio Amplifier Board

👉 For Pi, **PAM8403 is easiest**.

---

# ✅ Step 1 — Install Raspberry Pi OS

Use:

Raspberry Pi Imager

Flash:

Raspberry Pi OS Lite

---

# ✅ Step 2 — Boot Pi and connect internet

Run:

```bash id="n8s2lq"
sudo apt update
sudo apt upgrade -y
```

---

# ✅ Step 3 — Install required packages

```bash id="frw8c1"
sudo apt install python3 python3-pip ffmpeg -y
pip3 install flask
```

---

# ✅ Step 4 — Create project folder

```bash id="6r7m2o"
mkdir ~/bird_audio
cd ~/bird_audio
mkdir sounds
mkdir templates
```

---

# ✅ Step 5 — Copy files

Put:

```text id="u2l7vx"
app.py
config.json
templates/index.html
```

into folder.

---

# ✅ Step 6 — Run test

```bash id="q5n0h9"
python3 app.py
```

---

# ✅ Step 7 — Open from mobile

Find IP:

```bash id="o8j3pw"
hostname -I
```

Example:

```text id="d2m4cx"
192.168.1.15
```

Open mobile:

```text id="f6q1va"
http://192.168.1.15:5000
```

---

# ✅ Step 8 — Enable audio output

Run:

```bash id="k4w9tr"
sudo raspi-config
```

Go:

```text id="n5z7y2"
System Options → Audio
```

Choose:

```text id="u9j1e6"
3.5mm jack
```

---

# ✅ Step 9 — Auto-start on boot

Create service:

```bash id="k0a6dp"
sudo nano /etc/systemd/system/birdsound.service
```

Paste:

[Unit]
Description=Bird Sound Portal
After=network.target

[Service]
ExecStart=/usr/bin/python3 /home/pi/bird_audio/app.py
WorkingDirectory=/home/pi/bird_audio
Restart=always
User=pi

[Install]
WantedBy=multi-user.target

---

Save:

```text id="r8e4pl"
CTRL+O
CTRL+X
```

---

# ✅ Step 10 — Enable auto boot

```bash id="z7m3fn"
sudo systemctl daemon-reload
sudo systemctl enable birdsound.service
sudo systemctl start birdsound.service
```

---

# ✅ Step 11 — Check running

```bash id="c4n8yb"
sudo systemctl status birdsound.service
```

---

# ✅ Step 12 — Auto hotspot (optional later)

Pi can create its own hotspot for field use.

---

# ✅ Best Speaker Wiring (recommended)

## PAM8403 amplifier

![Image](https://cdn.shopify.com/s/files/1/0300/6424/6919/files/PAM8403_module-pinout.jpg?v=1696573075)

![Image](https://i.sstatic.net/vnADi.jpg)

Connect:

```text id="k9w2s1"
Pi audio L/R → PAM8403 input
5V → amplifier
Speaker → amplifier output
```

---

# ✅ For your field device best practical setup

✔ Pi 4B
✔ PAM8403
✔ 5V 3A adapter
✔ Wi-Fi hotspot mode
✔ mobile control

---
