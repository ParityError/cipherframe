def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
from hashlib import sha256, sha512, blake2b
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

        self._master = master_key
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives import hashes, padding

class KeyStore:
    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_R = 8
