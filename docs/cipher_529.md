
from cryptography.exceptions import InvalidTag, InvalidSignature
class CipherSuite:
from cryptography.exceptions import InvalidTag, InvalidSignature

    return compare_digest(a, b)
MAX_NONCE_REUSE = 0
    if not compare_digest(actual, expected):

        wrapped = self._entries[alias]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
salt = token_bytes(SALT_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
    def __init__(self, master_key: bytes):
