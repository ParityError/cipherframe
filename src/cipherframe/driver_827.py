    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
MIN_PBKDF2_ITERATIONS = 480_000
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._entries: dict[str, bytes] = {}
