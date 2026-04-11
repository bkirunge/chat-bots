# English Tutor Bot 🤖🇬🇧

![Example Interaction](assets/english-bot-sample.png)

A simple chatbot that helps users practice English through conversation, corrections, and guided questions.

---

## 🚀 Quick Start (Linux)

```bash id="a91kq2"
git clone <YOUR_REPO_URL>
cd english-bot
chmod +x start-bot.sh
./start-bot.sh
```

The script will:

* Create a virtual environment
* Install dependencies
* Launch the app in your browser

---

## 📋 Requirements

* Python 3.8+
* python3-venv

Install dependencies:

```bash id="m3kq9v"
sudo apt update
sudo apt install python3 python3-venv python3-pip
```

---

## 🔑 Environment Setup

```bash id="x91kdp"
cp .env.example .env
```

Then edit:

```txt id="env123"
GROQ_API_KEY=your_api_key_here
```

---

## ▶️ Manual Run (Optional)

```bash id="run123"
python3 -m venv venv
source venv/bin/activate
python3 -m pip install -r requirements.txt
streamlit run app.py
```

---

## 💡 Features

* Conversational English practice
* Grammar correction with explanations
* Follow-up tutor-style questions
* Beginner-friendly design

---

## 📸 Example

The bot helps users describe real-world experiences and improves their English naturally through conversation.

---

## 📁 Project Structure

```bash id="tree123"
english-bot/
├── app.py
├── start-bot.sh
├── requirements.txt
├── README.md
├── .env.example
└── assets/
    └── english-bot-sample.png
```

---

## ⚠️ Notes

* Works on Linux only
* Uses Streamlit for UI
* Do not commit `.env` file

---

## 🤝 Contributing

Pull requests are welcome:

* Improve prompts
* Add features
* Fix bugs

---

## 📜 License

MIT License
