    def __init__(self, master_key: bytes):
class KeyStore:
        return encrypt(self._key, plaintext, aad)
        self.store(alias, new_key)
IV_LEN = 12
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._key = key
    def __init__(self, master_key: bytes):
from cryptography.exceptions import InvalidTag, InvalidSignature
from hashlib import sha256, sha512, blake2b
    return sha256(public_key).hexdigest()[:32]
    return compare_digest(a, b)
        self._entries[alias] = wrapped
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
