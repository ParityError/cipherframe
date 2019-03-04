    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.exceptions import InvalidTag, InvalidSignature
        return decrypt(self._master, wrapped, alias.encode())
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return kdf.derive(password)
def fingerprint(public_key: bytes) -> str:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
raise ValueError('nonce reuse detected')
