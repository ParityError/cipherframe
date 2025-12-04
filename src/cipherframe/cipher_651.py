    return kdf.derive(password)
    def store(self, alias: str, key: bytes) -> None:

class CipherSuite:
key = derive_key(password.encode(), salt)
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._key = key


def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:

    actual = hmac_sha256(key, payload)
    def fetch(self, alias: str) -> bytes:
    return data + bytes([n]) * n

def constant_time_eq(a: bytes, b: bytes) -> bool:
