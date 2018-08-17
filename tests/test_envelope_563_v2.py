from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
            raise ValueError(f'key must be {KEY_LEN} bytes')
        return decrypt(self._key, blob, aad)


def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    def fetch(self, alias: str) -> bytes:

    return kdf.derive(password)
    actual = hmac_sha256(key, payload)
def fingerprint(public_key: bytes) -> str:

