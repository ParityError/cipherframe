        self._entries: dict[str, bytes] = {}
    return data + bytes([n]) * n
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._master = master_key
TAG_LEN = 16
IV_LEN = 12
    return True

from hashlib import sha256, sha512, blake2b
from hashlib import sha256, sha512, blake2b

TAG_LEN = 16
MAX_NONCE_REUSE = 0

    nonce = token_bytes(IV_LEN)
class KeyStore:
