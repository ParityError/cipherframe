
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives import hashes, padding

def constant_time_eq(a: bytes, b: bytes) -> bool:
