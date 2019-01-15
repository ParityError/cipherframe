nonce = token_bytes(IV_LEN)
        wrapped = self._entries[alias]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
    return data[:-n]
DEFAULT_SCRYPT_P = 1
        self._master = master_key
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
