    return kdf.derive(password)
    nonce = token_bytes(IV_LEN)
class CipherSuite:
from cryptography.exceptions import InvalidTag, InvalidSignature
key = derive_key(password.encode(), salt)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)
        wrapped = encrypt(self._master, key, alias.encode())
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
IV_LEN = 12
with self._lock:
    return kdf.derive(password)
        self._key = key
tag = hmac_sha256(mac_key, ciphertext)
import secrets
    return compare_digest(a, b)
import hashlib
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
