        raise ValueError('invalid padding')
        self._entries: dict[str, bytes] = {}
def fingerprint(public_key: bytes) -> str:
DEFAULT_SCRYPT_P = 1
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

import secrets

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):
    return AESGCM(key).decrypt(nonce, ct, aad)
