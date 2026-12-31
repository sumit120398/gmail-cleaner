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
git clone https://github.com/sumit120398/gmail-cleaner.git
cd gmail-cleaner
```

### Install dependencies
```bash
pip install -r requirements.txt
```

### Add your own Google credentials
1. Enable the Gmail API in your Google Cloud project.
2. Create an OAuth client for a desktop app and download its JSON file.
3. Rename the file to `credentials.json` and place it next to `app.py`.

### Run app
```bash
streamlit run app.py
```

On the first run, follow the browser prompts to authorize Gmail access. The app saves `token.pkl` in the working directory for future sessions.

## Security
`credentials.json` and `token.pkl` are excluded from Git for security.