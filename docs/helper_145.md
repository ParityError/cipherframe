MAX_NONCE_REUSE = 0
    n = data[-1]
from cryptography.exceptions import InvalidTag, InvalidSignature
key = derive_key(password.encode(), salt)
    return True
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

tag = hmac_sha256(mac_key, ciphertext)
        self._entries[alias] = wrapped
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
