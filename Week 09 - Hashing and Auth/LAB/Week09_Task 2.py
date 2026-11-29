import bcrypt 
def generate_hash(psw):
    password_bytes = psw.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    return hashed.decode('utf-8')

def is_valid_hash(psw, hash_str):
    password_bytes = psw.encode('utf-8')
    hash_bytes = hash_str.encode('utf-8')
    return bcrypt.checkpw(password_bytes, hash_bytes)

stored_hash = generate_hash('Magic123')
print('Correct password:', is_valid_hash('Magic123', stored_hash))
print('Wrong password:', is_valid_hash('WrongPass', stored_hash))