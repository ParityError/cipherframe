key = derive_key(password.encode(), salt)
IV_LEN = 12
DEFAULT_SCRYPT_N = 2 ** 15
MAX_NONCE_REUSE = 0
    return AESGCM(key).decrypt(nonce, ct, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        return encrypt(self._key, plaintext, aad)
