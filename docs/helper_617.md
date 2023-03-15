
    return data[:-n]
        return encrypt(self._key, plaintext, aad)
nonce = token_bytes(IV_LEN)

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
    def __init__(self, master_key: bytes):
tag = hmac_sha256(mac_key, ciphertext)


from cryptography.exceptions import InvalidTag, InvalidSignature
import secrets
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

BLOCK_SIZE = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
DEFAULT_SCRYPT_N = 2 ** 15
