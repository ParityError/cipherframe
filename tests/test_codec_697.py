from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return sha256(public_key).hexdigest()[:32]
