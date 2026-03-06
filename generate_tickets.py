import pandas as pd
import random

login_issues = [
"User cannot login to email",
"Password reset not working",
"Account locked after multiple attempts",
"User cannot access shared drive",
"Login fails on company portal"
]

hardware_issues = [
"Laptop overheating after update",
"Keyboard not responding",
"Monitor not detected",
"Computer extremely slow today",
"Mouse disconnecting randomly"
]

network_issues = [
"VPN connection fails when remote",
"VPN disconnects randomly",
"Server connection timeout",
"Internet extremely slow",
"Cannot reach internal server"
]

all_issues = login_issues + hardware_issues + network_issues

tickets = []

for i in range(200):

    ticket = {
        "ticket_id": i + 1,
        "description": random.choice(all_issues)
    }

    tickets.append(ticket)

df = pd.DataFrame(tickets)

df.to_csv("data/tickets.csv", index=False)

print("Fake tickets generated!")