all_emails = ["ram@test.com", "hari77@test.com"]
blacklisted = {"spam@test.com"}

current_email = "hari77@test.com"

if current_email in all_emails and current_email not in blacklisted:
    print("Email Sent")
else:
    print("Blocked")