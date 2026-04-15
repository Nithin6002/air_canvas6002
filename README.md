# 🎨 Air Canvas (Color-Based Virtual Drawing)

An interactive **Air Canvas application** built using **OpenCV and NumPy** that allows users to draw on a virtual screen using a colored object (like a blue marker cap) captured via webcam.

---

## 🚀 Features

* 🎯 Real-time object tracking using HSV color detection
* ✏️ Draw in air using a colored object
* 🎨 Multiple color selection (Blue, Green, Red, Yellow)
* 🧹 Clear canvas option
* ⚡ Smooth drawing with noise reduction
* 🖥️ Live tracking + mask visualization

---

## 🛠️ Tech Stack

* Python
* OpenCV
* NumPy
* Collections (Deque for stroke buffering)

---

## 📂 Project Structure

```
air_canvas/
│
├── main.py          # Main application file
├── README.md        # Project documentation
```

---

## ⚙️ Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/air-canvas.git
cd air-canvas
```

2. Create virtual environment (optional but recommended):

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install opencv-python numpy
```

---

## ▶️ Usage

Run the application:

```bash
python main.py
```

---

## 🎯 How It Works

1. The webcam captures live video feed
2. The system converts frames to **HSV color space**
3. A specific color (blue by default) is detected using thresholding
4. Contours are extracted to track object position
5. Movement is mapped as drawing on canvas

---

## 🎮 Controls

| Action           | Description    |
| ---------------- | -------------- |
| Move object      | Draw on screen |
| Hover on buttons | Change color   |
| CLEAR button     | Reset canvas   |

---

## ⚡ Requirements

* Python 3.8+
* Webcam

---

## 💡 Tips for Best Performance

* Use a **bright blue object** (marker cap recommended)
* Avoid background with similar color
* Ensure good lighting
* Keep camera stable

---

## 🚀 Future Improvements

* ✋ Hand gesture drawing (MediaPipe)
* 💾 Save drawings as images
* 🎨 Adjustable brush thickness
* 🧠 AI-based object tracking

---

## 🤝 Contributing

Feel free to fork this repo and improve it!

---

## 📜 License

This project is open-source and available under the MIT License.

---

## 🙌 Acknowledgements

* OpenCV community
* Python ecosystem

---

⭐ If you like this project, give it a star!
