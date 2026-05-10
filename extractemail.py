import re

text = "Contact us at support@gmail.com or admin123@yahoo.com or test.user@outlook.com"


emails = re.findall(r'\b[\w\.-]+@[\w\.-]+\.\w+\b', text)

usernames = [email.split('@')[0] for email in emails]

print("Emails:", emails)
print("Usernames:", usernames)