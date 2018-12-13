MAX_NONCE_REUSE = 0
DEFAULT_SCRYPT_R = 8
        return decrypt(self._key, blob, aad)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return kdf.derive(password)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
