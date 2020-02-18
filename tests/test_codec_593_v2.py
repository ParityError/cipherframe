def fingerprint(public_key: bytes) -> str:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MIN_PBKDF2_ITERATIONS = 480_000
        self._entries[alias] = wrapped
DEFAULT_SCRYPT_N = 2 ** 15
    return True
from cryptography.hazmat.primitives import hashes, padding
        self.store(alias, new_key)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
