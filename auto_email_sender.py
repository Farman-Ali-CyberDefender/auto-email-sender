import os
import smtplib
import threading
import tkinter as tk
from email.message import EmailMessage
from tkinter import messagebox
from plyer import notification

RECIPIENTS_FILE = "recipients.txt"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587


def load_recipients() -> list[str]:
    if not os.path.exists(RECIPIENTS_FILE):
        return []
    with open(RECIPIENTS_FILE, "r", encoding="utf-8") as file:
        return [line.strip() for line in file if line.strip()]


def add_email() -> None:
    recipient_email = entry_to.get().strip()
    if not recipient_email or "@" not in recipient_email or "." not in recipient_email.split("@")[-1]:
        messagebox.showwarning("Invalid Email", "Please enter a valid recipient email address.")
        return

    with open(RECIPIENTS_FILE, "a", encoding="utf-8") as file:
        file.write(recipient_email + "\n")

    entry_to.delete(0, tk.END)
    messagebox.showinfo("Added", f"Added {recipient_email} to {RECIPIENTS_FILE}.")


def _send_emails_worker(
    sender_email: str,
    app_password: str,
    subject: str,
    message_body: str,
    recipients: list[str],
) -> None:
    sent_count = 0
    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT, timeout=15) as server:
            server.ehlo()
            server.starttls()
            server.ehlo()
            server.login(sender_email, app_password)

            for recipient in recipients:
                msg = EmailMessage()
                msg["From"] = sender_email
                msg["To"] = recipient
                msg["Subject"] = subject
                msg.set_content(message_body)

                server.send_message(msg)
                sent_count += 1

                notification.notify(
                    title="Auto Email Sender",
                    message=f"Email sent to {recipient}",
                    timeout=5,
                )

        window.after(
            0,
            lambda: messagebox.showinfo("Completed", f"Sent {sent_count} email(s) successfully."),
        )
    except Exception as exc:
        window.after(
            0,
            lambda err=str(exc): messagebox.showerror("Error", f"Failed to send emails:\n{err}"),
        )
    finally:
        window.after(0, lambda: send_button.config(state=tk.NORMAL))


def send_email() -> None:
    sender_email = entry_email.get().strip()
    app_password = entry_password.get().strip()
    subject = entry_subject.get().strip()
    message_body = entry_msg.get("1.0", tk.END).strip()
    recipients = load_recipients()

    if not sender_email or not app_password or not subject or not message_body:
        messagebox.showwarning("Missing Fields", "Please fill in all fields.")
        return

    if not recipients:
        messagebox.showwarning("No Recipients", "Add at least one recipient email first.")
        return

    send_button.config(state=tk.DISABLED)
    threading.Thread(
        target=_send_emails_worker,
        args=(sender_email, app_password, subject, message_body, recipients),
        daemon=True,
    ).start()


# Tkinter GUI Setup
window = tk.Tk()
window.title("Auto Email Sender")
window.geometry("460x290")
window.columnconfigure(1, weight=1)
window.rowconfigure(1, weight=1)

tk.Label(window, text="Subject:").grid(row=0, column=0, padx=8, pady=6, sticky="w")
entry_subject = tk.Entry(window)
entry_subject.grid(row=0, column=1, columnspan=2, padx=8, pady=6, sticky="ew")

tk.Label(window, text="Message:").grid(row=1, column=0, padx=8, pady=6, sticky="nw")
entry_msg = tk.Text(window, height=5, wrap=tk.WORD)
entry_msg.grid(row=1, column=1, columnspan=2, padx=8, pady=6, sticky="nsew")

tk.Label(window, text="Gmail Address:").grid(row=2, column=0, padx=8, pady=6, sticky="w")
entry_email = tk.Entry(window)
entry_email.grid(row=2, column=1, columnspan=2, padx=8, pady=6, sticky="ew")

tk.Label(window, text="App Password:").grid(row=3, column=0, padx=8, pady=6, sticky="w")
entry_password = tk.Entry(window, show="*")
entry_password.grid(row=3, column=1, columnspan=2, padx=8, pady=6, sticky="ew")

tk.Label(window, text="Recipient:").grid(row=4, column=0, padx=8, pady=6, sticky="w")
entry_to = tk.Entry(window)
entry_to.grid(row=4, column=1, padx=8, pady=6, sticky="ew")

add_button = tk.Button(window, text="Add!", command=add_email)
add_button.grid(row=4, column=2, padx=(0, 8), pady=6)

send_button = tk.Button(
    window,
    text="Send Email",
    command=send_email,
    bg="#1a73e8",
    fg="white",
)
send_button.grid(row=5, column=1, columnspan=2, padx=8, pady=10, sticky="ew")

window.mainloop()
