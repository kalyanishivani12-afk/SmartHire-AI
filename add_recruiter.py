import json

# Recruiter details from keyboard
name = input("Enter recruiter name: ")
company = input("Enter company name: ")
email = input("Enter email: ")
phone = input("Enter phone number: ")

recruiter = {
    "name": name,
    "company": company,
    "email": email,
    "phone": phone
}

try:
    with open("recruiters.json", "r") as file:
        data = json.load(file)
except:
    data = {"recruiters": []}

data["recruiters"].append(recruiter)

with open("recruiters.json", "w") as file:
    json.dump(data, file, indent=4)

print("Recruiter added successfully!")
