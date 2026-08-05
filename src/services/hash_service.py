import bcrypt


def hashPassword(password: str):
    password_bytes = password.encode('utf-8')
    hash = bcrypt.hashpw(password_bytes, bcrypt.gensalt())

    return hash

def verify_hash(plain_password: str, hashed_password) -> bool:
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password)
