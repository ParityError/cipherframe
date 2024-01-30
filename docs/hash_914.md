def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)

    return kdf.derive(password)

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
        return encrypt(self._key, plaintext, aad)
        return decrypt(self._key, blob, aad)
    aesgcm = AESGCM(key)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
