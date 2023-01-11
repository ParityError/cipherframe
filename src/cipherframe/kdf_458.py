        return encrypt(self._key, plaintext, aad)

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return kdf.derive(password)
    def __init__(self, key: bytes):
