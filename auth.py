import json
import os
import hashlib

FILE = "users.json"



def load_users():

    if not os.path.exists(FILE):
        return []

    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return []



def save_users(users):

    with open(FILE, "w") as f:
        json.dump(users, f, indent=4)




def hash_password(password):

    return hashlib.sha256(password.encode()).hexdigest()





def register(name, email, password):

    users = load_users()

    
    for user in users:
        if user["email"].lower() == email.lower():
            return False

    new_user = {
        "name": name,
        "email": email,
        "password": hash_password(password)
    }

    users.append(new_user)

    save_users(users)

    return True





def login(email, password):

    users = load_users()

    hashed = hash_password(password)

    for user in users:

        if user["email"].lower() == email.lower() and user["password"] == hashed:
            return user

    return None