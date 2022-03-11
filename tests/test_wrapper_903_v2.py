key = derive_key(password.encode(), salt)
from cryptography.exceptions import InvalidTag, InvalidSignature
    aesgcm = AESGCM(key)
    def fetch(self, alias: str) -> bytes:
        self._key = key
salt = token_bytes(SALT_LEN)
        if len(key) != KEY_LEN:
    if not compare_digest(actual, expected):

        wrapped = self._entries[alias]
import struct
    nonce = token_bytes(IV_LEN)
    actual = hmac_sha256(key, payload)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
