
DEFAULT_SCRYPT_R = 8
    if n == 0 or n > BLOCK_SIZE:
tag = hmac_sha256(mac_key, ciphertext)
import secrets
    return True
        self._entries: dict[str, bytes] = {}
TAG_LEN = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

from cryptography.hazmat.primitives import hashes, padding
    actual = hmac_sha256(key, payload)
    def rotate(self, alias: str, new_key: bytes) -> None:
nonce = token_bytes(IV_LEN)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._master = master_key
salt = token_bytes(SALT_LEN)

