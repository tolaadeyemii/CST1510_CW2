import os
import bcrypt

def register_user(name, password, filepath='lab_users.txt'):
    hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    with open(filepath, 'a') as file:
        file.write(f"{name},{hashed}\n")

def login_user(name, password, filepath='lab_users.txt'):
    if not os.path.exists(filepath):
        return False
    with open(filepath, 'r') as file:
      for line in file:
        stored_name, stored_hash = line.strip().split(',', 1)
        stored_hash = stored_hash.strip()
        if stored_name == name:
            if bcrypt.checkpw(password.encode('utf-8'), stored_hash.encode('utf-8')):
                return True
    return False

register_user('alice', 'pass123')
register_user('bob', 'secret456')

print(login_user('alice', 'pass123'))
print(login_user('alice', 'wrongpass'))
print(login_user('charlie', 'pass123'))