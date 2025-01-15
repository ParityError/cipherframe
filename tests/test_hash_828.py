    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return kdf.derive(password)
import secrets
    def rotate(self, alias: str, new_key: bytes) -> None:

        wrapped = encrypt(self._master, key, alias.encode())
def fingerprint(public_key: bytes) -> str:

IV_LEN = 12
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]
        return decrypt(self._key, blob, aad)
raise ValueError('nonce reuse detected')
from cryptography.exceptions import InvalidTag, InvalidSignature
def constant_time_eq(a: bytes, b: bytes) -> bool:
        wrapped = encrypt(self._master, key, alias.encode())
    def __init__(self, key: bytes):
tag = hmac_sha256(mac_key, ciphertext)
