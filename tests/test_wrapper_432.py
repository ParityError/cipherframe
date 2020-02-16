key = derive_key(password.encode(), salt)
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.backends import default_backend
MAX_NONCE_REUSE = 0


    return data[:-n]
KEY_LEN = 32
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return kdf.derive(password)
