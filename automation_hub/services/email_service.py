import os
import smtplib
import yaml
import gspread
from typing import List, Optional
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from google.oauth2.service_account import Credentials

# ---------------- Absolute Path to YAML ---------------- #
CONFIG_PATH = r"C:\Users\conta\Downloads\SaaS (2)\SaaS\saas-platform\automation_hub\config\config.yaml"

# ---------------- Load Email Config ---------------- #
if not os.path.exists(CONFIG_PATH):
    raise FileNotFoundError(f"Config file not found: {CONFIG_PATH}")

with open(CONFIG_PATH, "r") as f:
    config = yaml.safe_load(f)

EMAIL_CONF = config.get("email")
if not EMAIL_CONF or not isinstance(EMAIL_CONF, dict):
    raise ValueError("No valid 'email' section found in config.yaml")

required_keys = ["from", "password", "smtp_host", "smtp_port", "from_name"]
for key in required_keys:
    if key not in EMAIL_CONF:
        raise KeyError(f"Missing '{key}' in 'email' config section")


# ---------------- Core Email Function ---------------- #
def send_email(conf: dict, to_name: str, to_email: str, attachment_path: Optional[str] = None):
    msg = MIMEMultipart()
    msg["From"] = f"{conf['from_name']} <{conf['from']}>"
    msg["To"] = to_email
    msg["Subject"] = "Test Email from Hostinger"

    msg.attach(MIMEText(f"Hi {to_name},\n\nThis is a test email.\n\nRegards,\n{conf['from_name']}", "plain"))

    if attachment_path:
        if not os.path.exists(attachment_path):
            raise FileNotFoundError(f"Attachment not found: {attachment_path}")
        import mimetypes
        mime_type, _ = mimetypes.guess_type(attachment_path)
        maintype, subtype = (mime_type or "application/octet-stream").split("/")
        with open(attachment_path, "rb") as file:
            part = MIMEBase(maintype, subtype)
            part.set_payload(file.read())
            encoders.encode_base64(part)
            part.add_header("Content-Disposition", f"attachment; filename={os.path.basename(attachment_path)}")
            msg.attach(part)

    try:
        with smtplib.SMTP_SSL(conf["smtp_host"], int(conf["smtp_port"])) as server:
            server.login(conf["from"], conf["password"])
            server.sendmail(conf["from"], to_email, msg.as_string())
        return {"status": "success", "to": to_email}
    except Exception as e:
        return {"status": "error", "to": to_email, "error": str(e)}


# ---------------- Bulk Email Function ---------------- #
def send_bulk(recipients, attachment_path: Optional[str] = None):
    if not isinstance(recipients, list):
        raise ValueError("Recipients must be a list of dicts with 'Name' and 'Email' keys")
    for r in recipients:
        if not isinstance(r, dict) or "Name" not in r or "Email" not in r:
            raise ValueError("Each recipient must be a dict with 'Name' and 'Email' keys")

    results = []
    for row in recipients:
        name = row.get("Name", "User").strip()
        email = row.get("Email", "").strip()

        if not email:
            results.append({"status": "skipped", "reason": "No email provided", "row": row})
            continue

        result = send_email(EMAIL_CONF, name, email, attachment_path)
        results.append(result)

    return {"emails": results}


# ---------------- Google Sheets Reader (Fixed) ---------------- #
def get_recipients_from_google_sheet(sheet_id: str, worksheet_name: str) -> List[dict]:
    creds_path = r"C:\Users\conta\Downloads\SaaS (2)\SaaS\saas-platform\backend\service_account.json"
    scopes = ["https://www.googleapis.com/auth/spreadsheets.readonly"]

    creds = Credentials.from_service_account_file(creds_path, scopes=scopes)
    client = gspread.authorize(creds)

    sheet = client.open_by_key(sheet_id)
    worksheet = sheet.worksheet(worksheet_name)

    # Force header normalization
    raw_data = worksheet.get_all_records(empty2none=True, head=1)

    recipients = []
    for row in raw_data:
        if not isinstance(row, dict):
            continue

        # Normalize headers and values
        normalized = {str(k).strip().capitalize(): (str(v).strip() if v else "") for k, v in row.items()}

        name = normalized.get("Name", "")
        email = normalized.get("Email", "")

        if name and email:
            recipients.append({"Name": name, "Email": email})

    return recipients


# ---------------- Example Runner ---------------- #
if __name__ == "__main__":
    SHEET_ID = "1UCDq414BA5x8v7JhrQOScMfxqdYpa7tS_u5n_0NTQD0"
    WORKSHEET_NAME = "Email"  # Ensure this matches your tab name exactly

    recipients = get_recipients_from_google_sheet(SHEET_ID, WORKSHEET_NAME)
    print("Fetched Recipients:", recipients)

    if recipients:
        result = send_bulk(recipients)
        print(result)
    else:
        print("No valid recipients found. Please check your sheet.")
