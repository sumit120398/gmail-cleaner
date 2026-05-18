import streamlit as st
import pandas as pd
import os
import pickle

from collections import Counter
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = [
    "https://www.googleapis.com/auth/gmail.modify",
    "https://www.googleapis.com/auth/gmail.settings.basic"
]


# ---------------------
# AUTH
# ---------------------
def authenticate():
    creds = None

    if os.path.exists("token.pkl"):
        with open("token.pkl", "rb") as f:
            creds = pickle.load(f)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json",
                SCOPES
            )
            creds = flow.run_local_server(port=0)

        with open("token.pkl", "wb") as f:
            pickle.dump(creds, f)

    return build("gmail", "v1", credentials=creds)


# ---------------------
# GET SENDERS
# ---------------------
def get_senders(service, max_results=200):
    results = service.users().messages().list(
        userId="me",
        maxResults=max_results
    ).execute()

    messages = results.get("messages", [])
    senders = []

    for msg in messages:
        data = service.users().messages().get(
            userId="me",
            id=msg["id"],
            format="metadata",
            metadataHeaders=["From"]
        ).execute()

        headers = data["payload"]["headers"]

        for h in headers:
            if h["name"] == "From":
                senders.append(h["value"])

    return Counter(senders)


# ---------------------
# CREATE FILTER
# ---------------------
def block_sender(service, sender):
    body = {
        "criteria": {
            "from": sender
        },
        "action": {
            "addLabelIds": ["TRASH"]
        }
    }

    service.users().settings().filters().create(
        userId="me",
        body=body
    ).execute()


# ---------------------
# APP
# ---------------------
st.title("📧 Gmail Cleaner")

service = authenticate()
st.success("Connected!")

sender_counts = get_senders(service)

df = pd.DataFrame(
    sender_counts.items(),
    columns=["Sender", "Count"]
).sort_values("Count", ascending=False)

st.write("### Select senders you don't want emails from")

selected = st.multiselect(
    "Choose senders",
    df["Sender"].tolist()
)

st.dataframe(df)

if st.button("🚫 Delete future emails from selected senders"):
    for sender in selected:
        block_sender(service, sender)

    st.success("Done! Future emails from selected senders will go to Trash.")