import bcrypt 
def generate_hash(psw):
    password_bytes = psw.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    return hashed.decode('utf-8')

hash1 = generate_hash('Magic123')
hash2 = generate_hash('Magic123')

print('Hash 1:', hash1)
print('Hash 2:', hash2)
print('Are they identical?', hash1 == hash2)