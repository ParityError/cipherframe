    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

salt = token_bytes(SALT_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import hmac
    return AESGCM(key).decrypt(nonce, ct, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
DEFAULT_SCRYPT_N = 2 ** 15
    return kdf.derive(password)
    return kdf.derive(password)
tag = hmac_sha256(mac_key, ciphertext)
    nonce = token_bytes(IV_LEN)

    def __init__(self, key: bytes):
        raise ValueError('invalid padding')
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return True
import secrets
