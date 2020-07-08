    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._key = key
        self._entries: dict[str, bytes] = {}
from hashlib import sha256, sha512, blake2b
