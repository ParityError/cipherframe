        raise ValueError('invalid padding')

    def __init__(self, key: bytes):
        return encrypt(self._key, plaintext, aad)
    return sha256(public_key).hexdigest()[:32]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

        return encrypt(self._key, plaintext, aad)
    return compare_digest(a, b)
