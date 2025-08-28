### WakeVision 👁️⚡

**Real-time Drowsiness & Attention Detection using MediaPipe, OpenCV, and Python**

WakeVision is a lightweight AI-powered system that detects **drowsiness** and **distraction** in real-time using a webcam.
By analyzing **eye aspect ratio (EAR)** and **iris gaze tracking**, it determines whether the user is **attentive, distracted, or drowsy**.
When drowsiness is detected, WakeVision issues a **voice alert** to help prevent accidents or loss of focus.

---

## ✨ Features

* 🎯 **Real-time face mesh tracking** using MediaPipe
* 👀 **Eye Aspect Ratio (EAR)** for blink & drowsiness detection
* 👓 **Gaze direction estimation** (Left, Right, Up, Down, Diagonals, Center)
* 📊 Status classification: **Attentive / Distracted / Drowsy**
* 🔊 **Voice alerts**: “Wake up!” on prolonged drowsiness
* ⚡ **Runs on CPU**, no need for GPU
* 🚗 Applications: **Driver safety, e-learning, productivity monitoring**

---

## 📂 Project Structure

```
WakeVision/
│── wakevision.py        # Main script
│── requirements.txt     # Dependencies
│── README.md            # Documentation
│── .gitignore           # Ignore cache/venv files (optional)
```

---

## ⚙️ Installation

Clone this repo:

```bash
git clone https://github.com/your-username/WakeVision.git
cd WakeVision
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🚀 Usage

Run the script:

```bash
python wakevision.py
```

* A webcam window will open.
* Status will be displayed on screen: **Attentive / Distracted / Drowsy**
* If drowsy for too long → 🔊 you’ll hear **“Wake up!”**
* Press **`q`** to exit.

---

##  Example statuses:

* 🟢 **Attentive** → Looking forward, eyes open
* 🟡 **Distracted** → Looking away (left/right/up/down)
* 🔴 **Drowsy** → Eyes closed for too long

---

## 📌 Applications

* 🚗 **Driver Monitoring System** – Prevent accidents due to drowsy driving
* 🎓 **E-learning Monitoring** – Track student attentiveness during online classes
* 🏢 **Workplace Productivity** – Detect distraction at work

---

## 🤝 Contributing

Pull requests are welcome!
For major changes, open an issue first to discuss what you’d like to modify.

---

## 📜 License

This project is licensed under the **MIT License** – feel free to use, modify, and share.

---
