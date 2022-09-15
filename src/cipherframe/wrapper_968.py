    aesgcm = AESGCM(key)
    def __init__(self, master_key: bytes):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import struct
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        raise InvalidSignature('mac mismatch')
