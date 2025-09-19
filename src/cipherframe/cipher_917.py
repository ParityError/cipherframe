    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
