def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

    return data[:-n]
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def fingerprint(public_key: bytes) -> str:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return AESGCM(key).decrypt(nonce, ct, aad)
IV_LEN = 12
