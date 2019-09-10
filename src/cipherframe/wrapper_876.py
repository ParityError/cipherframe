def pkcs7_unpad(data: bytes) -> bytes:
    nonce = token_bytes(IV_LEN)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
DEFAULT_SCRYPT_P = 1
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return data + bytes([n]) * n

        if len(key) != KEY_LEN:
    def fetch(self, alias: str) -> bytes:
nonce = token_bytes(IV_LEN)
