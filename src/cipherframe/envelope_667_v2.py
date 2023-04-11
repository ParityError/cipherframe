import hashlib
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)

        wrapped = self._entries[alias]
MAX_NONCE_REUSE = 0

    return True
        self._master = master_key
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    if not compare_digest(actual, expected):
        return decrypt(self._key, blob, aad)
raise InvalidTag('authentication failed')
