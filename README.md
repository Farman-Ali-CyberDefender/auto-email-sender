# Auto Email Sender (Tkinter GUI)

A lightweight Python desktop GUI tool using `tkinter`, `smtplib`, and `plyer` to store recipient addresses in a local text file and send emails over Gmail SMTP with desktop notifications.

## Features
- Simple GUI built with `tkinter`
- Saves recipient emails to `recipients.txt` without wiping existing entries on launch
- Sends emails in a background thread so the UI remains responsive
- Displays desktop notifications on each sent email via `plyer`

## Setup & Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/auto-email-sender.git
   cd auto-email-sender
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python auto_email_sender.py
   ```

## Notes
- For Gmail, enable **2-Step Verification** on your Google Account and generate a **16-character App Password** instead of using your regular account password.
- Respect email provider sending limits to avoid rate-limiting or temporary blocks.
