from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return kdf.derive(password)
        return encrypt(self._key, plaintext, aad)
TAG_LEN = 16

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
MIN_PBKDF2_ITERATIONS = 480_000
