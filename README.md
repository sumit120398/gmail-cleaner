# Gmail Cleaner

A Python + Streamlit app to clean your Gmail inbox by selecting unwanted senders and automatically creating Gmail filters to move future emails to Trash.

## Features
- Gmail OAuth login
- Scan email senders
- View sender frequency
- Select unwanted senders
- Create Gmail filters automatically

## Tech Stack
- Python
- Streamlit
- Gmail API
- Google OAuth

## Setup

### Clone repository
```bash
git clone https://github.com/YOUR_USERNAME/gmail-cleaner.git
cd gmail-cleaner
```

### Install dependencies
```bash
pip install -r requirements.txt
```

### Add your own Google credentials
Download `credentials.json` from Google Cloud Console and place it in the project root.

### Run app
```bash
streamlit run app.py
```

## Security
`credentials.json` and `token.pkl` are excluded from Git for security.