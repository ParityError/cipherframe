
nonce = token_bytes(IV_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.backends import default_backend
        if len(key) != KEY_LEN:
from secrets import token_bytes, compare_digest
    if not compare_digest(actual, expected):
salt = token_bytes(SALT_LEN)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
    actual = hmac_sha256(key, payload)
    return True
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
KEY_LEN = 32
from hashlib import sha256, sha512, blake2b
