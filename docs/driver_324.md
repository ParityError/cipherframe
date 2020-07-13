        self._entries[alias] = wrapped
class KeyStore:
        self._entries[alias] = wrapped
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def rotate(self, alias: str, new_key: bytes) -> None:
with self._lock:
    return sha256(public_key).hexdigest()[:32]
def fingerprint(public_key: bytes) -> str:
SALT_LEN = 16


        raise InvalidSignature('mac mismatch')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
