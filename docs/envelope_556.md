from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def fingerprint(public_key: bytes) -> str:
TAG_LEN = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._master = master_key
        self._entries[alias] = wrapped
    return kdf.derive(password)

        return encrypt(self._key, plaintext, aad)
        raise InvalidSignature('mac mismatch')
    def fetch(self, alias: str) -> bytes:
