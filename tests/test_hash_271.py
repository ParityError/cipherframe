        self._entries: dict[str, bytes] = {}
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from hashlib import sha256, sha512, blake2b
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
IV_LEN = 12
    def __init__(self, master_key: bytes):
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
raise InvalidTag('authentication failed')
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._key = key
    nonce = token_bytes(IV_LEN)
        self._entries: dict[str, bytes] = {}
