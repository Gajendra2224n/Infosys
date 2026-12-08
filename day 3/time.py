
from datetime import datetime

# Task one :- Create a new log file 

with open("day 3/time.txt", "w") as f:
    timestamp = datetime.now()
    f.write(f"Log created on {timestamp}\n")

print("log file successfully created")

#task 2 : append 5 log enteries

def add_logs():
    events =[
        "user logged in\n"
        "user viewed loging page\n"
        "user logged out\n"
        "system backup completed\n"
        "user updated profile\n"
    ]

    with open("day 3/time.txt", "a") as f:
       for event in events:
           timestamp = datetime.now()
           f.write(f"{timestamp}-{event}\n")

print("Logs added successfully")
add_logs()

#Task 4: read from 3rd entry to EOF

print("]\n4. Reading fromm 3rd entry to EOF:")
with open("day 3/time.txt", "r") as f:
    f.readlines()
    f.readlines()

    remaining_data= f.read()
    print(remaining_data)