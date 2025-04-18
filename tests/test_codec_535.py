from cryptography.hazmat.primitives.kdf.hkdf import HKDF
salt = token_bytes(SALT_LEN)
import secrets
        self._entries[alias] = wrapped

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
raise ValueError('nonce reuse detected')
salt = token_bytes(SALT_LEN)
key = derive_key(password.encode(), salt)
