        self._entries[alias] = wrapped
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._entries[alias] = wrapped


from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._key = key
DEFAULT_SCRYPT_R = 8
        return encrypt(self._key, plaintext, aad)
    return sha256(public_key).hexdigest()[:32]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
