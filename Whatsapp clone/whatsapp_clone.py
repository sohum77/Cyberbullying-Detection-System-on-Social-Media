import warnings
warnings.filterwarnings("ignore", message="Trying to unpickle estimator")

import warnings
warnings.filterwarnings("ignore", message="Trying to unpickle estimator")


import warnings
warnings.filterwarnings("ignore", message="Trying to unpickle estimator")


import sys
import pickle
import logging
from pathlib import Path
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QLineEdit, QListWidget, QListWidgetItem,
                             QTextEdit, QPushButton, QMessageBox)
from PyQt5.QtGui import QPixmap, QFont, QIcon
from PyQt5.QtCore import Qt, QSize, QDateTime

# Base directory of this script (works irrespective of current working directory)
BASE_DIR = Path(__file__).resolve().parent

def asset_path(*parts):
    """Build absolute path to an asset inside the project (str)."""
    return str(BASE_DIR.joinpath(*parts))

def file_exists_warn(path):
    p = Path(path)
    if not p.exists():
        print(f"WARNING: asset not found -> {p}")

# ---- Logging setup ----
LOGFILE = str(BASE_DIR.joinpath("cyber_logs.txt"))
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s  %(levelname)s  %(message)s',
    handlers=[
        logging.StreamHandler(),                # show in console
        logging.FileHandler(LOGFILE, mode='a')  # append to file
    ]
)
logger = logging.getLogger("CyberLogger")
logger.info("Starting WhatsApp Clone app (logging enabled).")

def label_name_from_pred(pred):
    """Return human-friendly label from model raw pred."""
    try:
        # numeric labels
        if isinstance(pred, (int, float)):
            if float(pred) == -1.0:
                return "CYBERBULLY"
            if float(pred) == 1.0:
                return "CYBERBULLY"
            if float(pred) == 0.0:
                return "CLEAN"
            # fallback threshold-ish
            if float(pred) > 0.5:
                return "CYBERBULLY"
            return "CLEAN"
        # string labels
        if isinstance(pred, str):
            p = pred.lower()
            if any(k in p for k in ["bully", "abuse", "toxic", "cyber", "hate", "insult", "yes"]):
                return "CYBERBULLY"
            if any(k in p for k in ["clean", "no", "not", "0", "negative"]):
                return "CLEAN"
            return pred.upper()
    except Exception:
        pass
    return "UNKNOWN"

# Load Cyberbullying Detection Model (use absolute paths)
MODEL_PATH = asset_path("cyber_model.pkl")
VECT_PATH = asset_path("vectorizer.pkl")
file_exists_warn(MODEL_PATH)
file_exists_warn(VECT_PATH)

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)
logger.info("Loaded model from %s", MODEL_PATH)
with open(VECT_PATH, "rb") as f:
    vectorizer = pickle.load(f)
logger.info("Loaded vectorizer from %s", VECT_PATH)

class WhatsAppClone(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("WhatsApp")
        self.setWindowIcon(QIcon(asset_path("assets", "whatsapp_icon.png")))
        self.setGeometry(200, 100, 1200, 720)
        self.dark_mode = False
        self.init_ui()

    def init_ui(self):
        self.layout = QHBoxLayout(self)

        # Sidebar
        sidebar = QVBoxLayout()
        sidebar.setContentsMargins(0, 0, 0, 0)

        # Top bar
        top_bar = QHBoxLayout()
        profile = QLabel()
        profile.setPixmap(QPixmap(asset_path("faces", "face_user.png")).scaled(40, 40, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        top_bar.addWidget(profile)

        name_label = QLabel("You")
        name_label.setFont(QFont("Arial", 12))
        top_bar.addWidget(name_label)
        top_bar.addStretch()

        toggle_theme_btn = QPushButton()
        toggle_theme_btn.setIcon(QIcon(asset_path("assets", "theme_icon.png")))
        toggle_theme_btn.setIconSize(QSize(24, 24))
        toggle_theme_btn.setStyleSheet("background: none; border: none;")
        toggle_theme_btn.clicked.connect(self.toggle_theme)
        top_bar.addWidget(toggle_theme_btn)

        sidebar.addLayout(top_bar)

        # Search bar
        search = QLineEdit()
        search.setPlaceholderText("Search or start new chat")
        search.setFixedHeight(30)
        search.setStyleSheet("border-radius: 15px; padding-left: 10px; background-color: white;")
        sidebar.addWidget(search)

        # Contact list
        self.contact_list = QListWidget()
        self.contacts = ["Alice", "Bob", "Charlie", "David", "Eva", "Frank", "George", "Hina", "Isha", "John"]
        self.chat_history_dict = {name: [f"{name}: Hello!"] for name in self.contacts}
        for name in self.contacts:
            image_path = asset_path("faces", f"face_{name.lower()}.png")
            file_exists_warn(image_path)
            icon = QIcon(image_path) if Path(image_path).exists() else QIcon()
            item = QListWidgetItem(icon, f"{name}\n{self.chat_history_dict[name][-1]}")
            self.contact_list.addItem(item)
        self.contact_list.setStyleSheet("background-color: white;")
        self.contact_list.clicked.connect(self.change_chat)
        sidebar.addWidget(self.contact_list)

        # Chat area
        chat_area = QVBoxLayout()
        chat_area.setContentsMargins(0, 0, 0, 0)

        # Chat header
        self.chat_header = QHBoxLayout()
        self.contact_pic = QLabel()
        contact_face_path = asset_path("faces", "face_alice.png")
        file_exists_warn(contact_face_path)
        self.contact_pic.setPixmap(QPixmap(contact_face_path).scaled(40, 40, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        self.chat_header.addWidget(self.contact_pic)

        self.contact_name = QLabel("Alice")
        self.contact_name.setFont(QFont("Segoe UI", 13, QFont.Bold))
        self.chat_header.addWidget(self.contact_name)

        self.status_label = QLabel("online")
        self.status_label.setFont(QFont("Segoe UI", 9))
        self.status_label.setStyleSheet("color: gray;")
        self.chat_header.addWidget(self.status_label)
        self.chat_header.addStretch()

        for icon_filename in ["video_icon.png", "phone_icon.png", "menu_icon.png"]:
            icon_path = asset_path("assets", icon_filename)
            file_exists_warn(icon_path)
            btn = QLabel()
            pix = QPixmap(icon_path) if Path(icon_path).exists() else QPixmap()
            btn.setPixmap(pix.scaled(20, 20, Qt.KeepAspectRatio, Qt.SmoothTransformation))
            btn.setStyleSheet("margin-left: 12px; margin-top: 5px;")
            self.chat_header.addWidget(btn)

        chat_header_widget = QWidget()
        chat_header_widget.setStyleSheet("background-color: #e5ddd5; padding: 10px;")
        chat_header_widget.setLayout(self.chat_header)
        chat_area.addWidget(chat_header_widget)

        # Chat history view
        self.chat_history = QTextEdit()
        self.chat_history.setReadOnly(True)
        bg_light = asset_path("assets", "whatsapp_bg_light.jpg")
        file_exists_warn(bg_light)
        self.chat_history.setStyleSheet(f"""
            QTextEdit {{
                border: none;
                background-image: url('{bg_light}');
                background-attachment: fixed;
                background-position: center;
                background-repeat: no-repeat;
                background-size: cover;
                padding: 20px;
                font-family: 'Segoe UI';
                font-size: 12pt;
                color: black;
            }}
        """)
        chat_area.addWidget(self.chat_history)
        self.update_chat("Alice")

        # Message input
        input_layout = QHBoxLayout()
        for icon_filename in ["emoji_icon.png", "attach_icon.png"]:
            icon_path = asset_path("assets", icon_filename)
            file_exists_warn(icon_path)
            btn = QPushButton()
            btn.setIcon(QIcon(icon_path) if Path(icon_path).exists() else QIcon())
            btn.setIconSize(QSize(24, 24))
            btn.setStyleSheet("background: none; border: none; margin: 5px;")
            input_layout.addWidget(btn)

        self.message_input = QLineEdit()
        self.message_input.setPlaceholderText("Type a message")
        self.set_message_input_style()
        self.message_input.returnPressed.connect(self.choose_message_type)
        input_layout.addWidget(self.message_input)

        mic_path = asset_path("assets", "mic_icon.png")
        file_exists_warn(mic_path)
        mic_btn = QPushButton()
        mic_btn.setIcon(QIcon(mic_path) if Path(mic_path).exists() else QIcon())
        mic_btn.setIconSize(QSize(24, 24))
        mic_btn.setStyleSheet("background: none; border: none;")
        input_layout.addWidget(mic_btn)

        send_path = asset_path("assets", "send_icon.png")
        file_exists_warn(send_path)
        send_btn = QPushButton()
        send_btn.setIcon(QIcon(send_path) if Path(send_path).exists() else QIcon())
        send_btn.setIconSize(QSize(24, 24))
        send_btn.setFixedSize(40, 40)
        send_btn.setStyleSheet("background: none; border: none;")
        send_btn.clicked.connect(self.choose_message_type)
        input_layout.addWidget(send_btn)

        input_widget = QWidget()
        input_widget.setStyleSheet("background-color: #f0f0f0; padding: 8px;")
        input_widget.setLayout(input_layout)
        chat_area.addWidget(input_widget)

        self.layout.addLayout(sidebar, 3)
        self.layout.addLayout(chat_area, 7)

    def set_message_input_style(self):
        if self.dark_mode:
            self.message_input.setStyleSheet("""
                QLineEdit {
                    border: none;
                    border-radius: 20px;
                    padding: 10px 15px;
                    background-color: white;
                    font-family: 'Segoe UI';
                    color: black;
                }
                QLineEdit::placeholder {
                    color: black;
                }
            """)
        else:
            self.message_input.setStyleSheet("""
                QLineEdit {
                    border: none;
                    border-radius: 20px;
                    padding: 10px 15px;
                    background-color: white;
                    font-family: 'Segoe UI';
                    color: black;
                }
                QLineEdit::placeholder {
                    color: gray;
                }
            """)

    def choose_message_type(self):
        msg = self.message_input.text().strip()
        if not msg:
            return

        # Normalize a bit (match training preprocess if any)
        msg_for_model = msg.lower().strip()

        # Vectorize with fallback
        try:
            msg_vector = vectorizer.transform([msg_for_model])
        except Exception as e:
            print("ERROR: vectorizer.transform failed:", e)
            try:
                msg_vector = vectorizer.transform([msg])
            except Exception as e2:
                print("Fallback vectorize also failed:", e2)
                QMessageBox.warning(self, "Error", "Model/vectorizer error — check console.")
                return

        # Do the prediction
        try:
            pred = None
            prob = None
            if hasattr(model, "predict"):
                pred = model.predict(msg_vector)[0]
            if hasattr(model, "predict_proba"):
                try:
                    probs = model.predict_proba(msg_vector)[0]
                    prob = float(probs.max())
                except Exception:
                    prob = None
            # If model did not provide pred via predict, try classes_ + probs
            if pred is None and hasattr(model, "predict_proba") and hasattr(model, "classes_"):
                probs = model.predict_proba(msg_vector)[0]
                idx = probs.argmax()
                pred = model.classes_[idx] if hasattr(model, "classes_") else idx

        except Exception as e:
            print("Error during model prediction:", e)
            QMessageBox.warning(self, "Model Error", "Prediction failed — check console.")
            return

        # Interpret prediction: your saved model uses -1 for bullying and 0 for clean
        is_bullying = False

        # Numeric labels (common case here: -1 => bullying)
        try:
            if isinstance(pred, (int, float)):
                if float(pred) == -1.0:
                    is_bullying = True
                elif float(pred) == 1.0:
                    is_bullying = True
                elif float(pred) > 0.5:
                    is_bullying = True
        except Exception:
            pass

        # String labels fallback
        try:
            if isinstance(pred, str):
                p_low = pred.lower()
                if any(k in p_low for k in ["bully", "abuse", "toxic", "cyber", "insult", "hate"]):
                    is_bullying = True
        except Exception:
            pass

        # If still unsure, use predict_proba heuristics when classes_ exists
        if not is_bullying and hasattr(model, "predict_proba") and hasattr(model, "classes_"):
            try:
                probs = model.predict_proba(msg_vector)[0]
                pos_idx = None
                for i, c in enumerate(model.classes_):
                    if str(c) in ("-1", "1", "yes") or (isinstance(c, str) and any(k in c.lower() for k in ["bully","abuse","toxic","cyber"])):
                        pos_idx = i
                        break
                if pos_idx is None:
                    pos_idx = probs.argmax()
                if probs[pos_idx] >= 0.5:
                    is_bullying = True
            except Exception as e:
                print("predict_proba handling error:", e)

        # Log the prediction (always log — useful for screenshots + debugging)
        human_label = label_name_from_pred(pred)
        prob_str = f"{prob:.2f}" if prob is not None else "N/A"
        try:
            logger.info('Message: "%s"  RawPred: %s  Label: %s  Prob: %s', msg, str(pred), human_label, prob_str)
        except Exception:
            # fallback to simple print if logging breaks for any reason
            print(f'Message: "{msg}"  RawPred: {pred}  Label: {human_label}  Prob: {prob_str}')

        # Final action
        if is_bullying:
            QMessageBox.warning(self, "Cyberbullying Detected", "⚠️ Your message was flagged as cyberbullying and was not sent.")
            self.message_input.clear()
            return
        else:
            self.send_message(msg, "Normal")

    def send_message(self, msg, tag):
        timestamp = QDateTime.currentDateTime().toString("hh:mm")
        bubble_color = "#005c4b" if self.dark_mode else "#DCF8C6"
        text_color = "#e9edef" if self.dark_mode else "black"
        self.chat_history.append(
            f"<div align='right' style='margin:5px;'>"
            f"<span style='background-color:{bubble_color}; padding:10px 12px; border-radius:10px; display:inline-block; color:{text_color};'>"
            f"<b>You ({tag}):</b> {msg}"
            f"<br><span style='font-size:8pt; color:#8696a0; float:right; margin-left:8px;'>{timestamp}</span>"
            f"</span></div>"
        )
        self.chat_history_dict[self.contact_name.text()].append(f"You: {msg}")
        # Log sending event as well (useful to confirm UI action in logs)
        try:
            logger.info('SENT: "%s"  Contact: %s  Time: %s', msg, self.contact_name.text(), timestamp)
        except Exception:
            print(f'SENT: "{msg}" Contact: {self.contact_name.text()} Time: {timestamp}')
        self.message_input.clear()
        self.status_label.setText("online")

    def update_chat(self, contact):
        self.chat_history.clear()
        for msg in self.chat_history_dict.get(contact, []):
            timestamp = QDateTime.currentDateTime().toString("hh:mm")
            if msg.startswith("You:"):
                message_text = msg.replace("You: ", "")
                bubble_color = "#005c4b" if self.dark_mode else "#DCF8C6"
                text_color = "#e9edef" if self.dark_mode else "black"
                self.chat_history.append(
                    f"<div align='right' style='margin:5px;'>"
                    f"<span style='background-color:{bubble_color}; padding:10px 12px; border-radius:10px; display:inline-block; color:{text_color};'>"
                    f"{message_text} "
                    f"<span style='font-size:8pt; color:#8696a0; float:right; margin-left:8px;'>{timestamp}</span>"
                    f"</span></div>"
                )
            else:
                sender, message_text = msg.split(": ", 1)
                bubble_color = "#202c33" if self.dark_mode else "#ffffff"
                text_color = "#e9edef" if self.dark_mode else "black"
                self.chat_history.append(
                    f"<div align='left' style='margin:5px;'>"
                    f"<span style='background-color:{bubble_color}; padding:10px 12px; border-radius:10px; display:inline-block; color:{text_color};'>"
                    f"{message_text} "
                    f"<span style='font-size:8pt; color:#8696a0; float:right; margin-left:8px;'>{timestamp}</span>"
                    f"</span></div>"
                )

    def change_chat(self):
        selected_item = self.contact_list.currentItem()
        contact_name = selected_item.text().split('\n')[0]
        self.contact_name.setText(contact_name)
        self.status_label.setText("online")
        profile_path = asset_path("faces", f"face_{contact_name.lower()}.png")
        file_exists_warn(profile_path)
        pix = QPixmap(profile_path) if Path(profile_path).exists() else QPixmap()
        self.contact_pic.setPixmap(pix.scaled(40, 40, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        self.update_chat(contact_name)

    def toggle_theme(self):
        self.dark_mode = not self.dark_mode
        if self.dark_mode:
            dark_bg = asset_path("assets", "whatsapp_bg_dark.jpg")
            file_exists_warn(dark_bg)
            self.setStyleSheet("background-color: #111b21; color: #e9edef;")
            self.chat_history.setStyleSheet(f"""
                QTextEdit {{
                    border: none;
                    background-image: url('{dark_bg}');
                    background-attachment: fixed;
                    background-position: center;
                    background-repeat: no-repeat;
                    background-size: cover;
                    padding: 20px;
                    font-family: 'Segoe UI';
                    font-size: 12pt;
                    color: #e9edef;
                }}
            """)
            self.contact_list.setStyleSheet("background-color: #202c33; color: #e9edef;")
            self.contact_name.setStyleSheet("color: #e9edef;")
            self.status_label.setStyleSheet("color: #8696a0;")
        else:
            light_bg = asset_path("assets", "whatsapp_bg_light.jpg")
            file_exists_warn(light_bg)
            self.setStyleSheet("background-color: white; color: black;")
            self.chat_history.setStyleSheet(f"""
                QTextEdit {{
                    border: none;
                    background-image: url('{light_bg}');
                    background-attachment: fixed;
                    background-position: center;
                    background-repeat: no-repeat;
                    background-size: cover;
                    padding: 20px;
                    font-family: 'Segoe UI';
                    font-size: 12pt;
                    color: black;
                }}
            """)
            self.contact_list.setStyleSheet("background-color: white; color: black;")
            self.contact_name.setStyleSheet("color: black;")
            self.status_label.setStyleSheet("color: gray;")
        self.set_message_input_style()
        self.update_chat(self.contact_name.text())

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = WhatsAppClone()
    window.show()
    sys.exit(app.exec_())
