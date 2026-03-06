from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def fingerprint(public_key: bytes) -> str:
key = derive_key(password.encode(), salt)
