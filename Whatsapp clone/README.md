# 💬 Cyberbullying Detection System on Social Media (WhatsApp Clone)

This project is a **Python-based WhatsApp Clone** integrated with a **Machine Learning model** that detects cyberbullying messages in real time. It demonstrates how **AI can be used to make online communication safer** by identifying and blocking harmful or offensive messages before they are sent.

---

## 🧠 About the Project

**Project Name:** Cyberbullying Detection System on Social Media (WhatsApp Clone)

**Description:**  
This project replicates a **WhatsApp-style chat interface** using **PyQt5**, providing a realistic chatting experience while integrating a **Cyberbullying Detection model** trained using **scikit-learn**.  
The system analyzes every message before sending it and blocks it if it’s detected as bullying, ensuring a safe digital communication environment.

**Key Features:**
- 💬 Realistic WhatsApp-like user interface built using PyQt5  
- 🧠 Real-time cyberbullying detection using ML model  
- 🌗 Light and Dark theme support  
- 😀 Emoji picker and 🎤 Microphone icon for realistic design  
- 🔍 Smart message response based on model predictions  

**Goal:**  
To show how artificial intelligence and user interface design can work together to **create safer online communication platforms** that prevent toxic or bullying messages before they’re sent.

---

### 🌍 Real-World Use Cases

This project’s concept and functionality can be extended into several real-world applications, such as:

1. **🔒 Social Media Platforms (Instagram, Twitter, Facebook):**  
   Integrate real-time message filtering systems that flag or hide cyberbullying comments before they are posted.

2. **💬 Messaging Apps (WhatsApp, Telegram, Discord):**  
   Detect and warn users if a message contains hate speech, harassment, or offensive language — preventing it from being sent.

3. **🏫 Educational Platforms & E-Learning Communities:**  
   Monitor student chats or discussion boards to maintain a safe and respectful online learning space.

4. **🧑‍💻 Corporate Communication Tools (Slack, Teams):**  
   Promote a positive and professional work environment by automatically filtering toxic messages in team chats.

5. **👨‍👩‍👧 Parental Control Applications:**  
   Help parents track and block harmful or threatening messages in children’s digital communication channels.

6. **🌐 Online Gaming Communities:**  
   Detect and suppress toxic in-game chat messages, reducing online harassment and improving player experience.

---

## ⚙️ How to Run the Project

### 🪄 Step-by-Step Instructions

1. **Ensure Python 3.10 or later** is installed on your computer.  
   You can check your version with:
   ```bash
   python --version
   ```

2. **Open PowerShell or Command Prompt** and navigate to your project folder:
   ```bash
   cd "D:\Data Science Projects\Cyberbullying Detection System on Social Media\WhatsApp clone"
   ```

3. **Create and activate a virtual environment:**
   ```bash
   python -m venv cybervenv
   .\cybervenv\Scripts\Activate.ps1
   ```

4. **Install all project dependencies:**
   ```bash
   python -m pip install -r Requirements.txt
   ```

5. **Run the WhatsApp Clone Application:**
   ```bash
   python whatsapp_clone.py
   ```

6. The **WhatsApp-style interface** will open. You can type messages and test the **cyberbullying detection** feature.

7. **Deactivate the environment** after use:
   ```bash
   deactivate
   ```

---

## 📁 Project Folder Structure

D:\Data Science Projects\Cyberbullying Detection System on Social Media\
│
├── cybervenv\                               # Virtual environment (ignored by Git)
│   ├── Include\
│   ├── Lib\
│   ├── Scripts\
│   └── pyvenv.cfg
│
└── WhatsApp clone\                          # Main project folder
    │
    ├── /assets/                             # UI icons and design assets
    │   ├── attach_icon.png
    │   ├── emoji_icon.png
    │   ├── menu_icon.png
    │   ├── mic_icon.png
    │   ├── phone_icon.png
    │   ├── profile.png
    │   ├── send_icon.png
    │   ├── theme_icon.png
    │   ├── video_icon.png
    │   ├── whatsapp_bg_dark.jpg
    │   ├── whatsapp_bg_light.jpg
    │   └── whatsapp_icon.png
    │
    ├── /data/                               # Utility scripts or dataset helpers
    │   └── csv_testing.py
    │
    ├── /faces/                              # Contact profile pictures
    │   ├── face_alice.png
    │   ├── face_bob.png
    │   ├── face_charlie.png
    │   ├── face_david.png
    │   ├── face_eva.png
    │   ├── face_frank.png
    │   ├── face_george.png
    │   ├── face_hina.png
    │   ├── face_isha.png
    │   ├── face_john.png
    │   └── face_user.png
    │
    ├── /Screenshots/                        # Project demonstration screenshots
    │   ├── 01_home_screen.png
    │   ├── 02_light_theme_chat.png
    │   ├── 03_dark_theme_chat.png
    │   ├── 04_safe_message.png
    │   ├── 05_bullying_message_blocked.png
    │   ├── 06_emoji_mic_feature.png
    │   ├── 07_console_output.png
    │   ├── 08_test_model_output.png
    │   ├── 09_dataset_snapshot.png
    │   └── 10_combined_view.png
    │
    ├── cyber_logs.txt                       # Log file generated during runtime
    ├── cyber_model.pkl                      # Trained ML model (ignored in GitHub)
    ├── cyberbullying_dataset.csv            # Training dataset (ignored in GitHub)
    ├── debug_model_check.py                 # Debugging model predictions
    ├── model.py                             # Model utility functions
    ├── README.md                            # Project documentation
    ├── Requirements.txt                     # Dependencies list
    ├── test_model.py                        # Model testing script
    ├── train_cyber_model.py                 # ML model training script
    ├── vectorizer.pkl                       # Text vectorizer (ignored in GitHub)
    ├── view_dataset_pretty.py               # Script for clean dataset preview
    └── whatsapp_clone.py                    # Main PyQt5 application

│
├── .gitattributes                           # Git settings for line endings and binaries
├── .gitignore                               # Git ignore rules for virtual env, models, logs, etc.

---

## 🧩 Requirements

| Package | Version (Recommended) | Purpose |
|----------|-----------------------|----------|
| **numpy** | 1.26.4 | Numerical and array operations |
| **scikit-learn** | 1.7.2 | Machine Learning model training and prediction |
| **scipy** | 1.16.2 | Scientific computing utilities |
| **pandas** | latest | Data handling and preprocessing |
| **PyQt5** | latest | GUI framework for the WhatsApp interface |
| **flask** | latest | (Optional) Future web integration |
| **emoji** | latest | Emoji support in chat |
| **joblib** | latest | Model serialization (save/load) |

Manual installation (if not using `Requirements.txt`):
```bash
python -m pip install numpy==1.26.4 scikit-learn==1.7.2 scipy==1.16.2 pandas PyQt5 flask emoji joblib
```

---

## 🧠 Model Information

The **machine learning model (`cyber_model.pkl`)** and **text vectorizer (`vectorizer.pkl`)** used in this project  
were **trained and provided by a group member** during collaborative development.  

I do **not have access to the original training code, dataset, or model configuration**.  
These files have been used **solely for demonstration and integration purposes** within this project.  

If there are any issues or copyright concerns regarding these model files,  
please contact me — I will remove or replace them immediately.

---

## 🧾 Source Acknowledgment

All **data, images, sounds, and icons** used in this project were collected from the internet.  
However, I **do not know or remember the exact sources** from which they were obtained.  

They have been included **only for educational and demonstration purposes**, not for any commercial or profit-making use.  
If any of these materials violate copyright or licensing, please contact me — I will immediately remove or replace them.

---

## 📸 Screenshots Preview

| Screenshot | Description |
|-------------|-------------|
| ![Home Screen](Screenshots/01_home_screen.png) | WhatsApp clone main interface |
| ![Light Theme](Screenshots/02_light_theme_chat.png) | Light theme chat mode |
| ![Dark Theme](Screenshots/03_dark_theme_chat.png) | Dark theme chat mode |
| ![Safe Message](Screenshots/04_safe_message.png) | Normal chat message sent |
| ![Blocked Message](Screenshots/05_bullying_message_blocked.png) | Cyberbullying message blocked |
| ![Combined View](Screenshots/10_combined_view.png) | Final combined output view |

---

## 🧑‍💻 Developer Information

**Developer:** Sohum Patil  
**Language:** Python  
**Framework:** PyQt5  
**Focus:** Data Science, AI, and GUI Integration  
**Purpose:** Educational & Portfolio Demonstration Project  

---

### 📬 Feedback
💌 For suggestions or collaboration:  
**sohum7even@gmail.com**

---

## ❤️ Thank You

This project was built with **curiosity, patience, and passion** — blending data science and UI design into one practical AI-based safety system.  
Your feedback and suggestions are always welcome! 🌱

