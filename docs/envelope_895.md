        if len(key) != KEY_LEN:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    actual = hmac_sha256(key, payload)
import secrets

from cryptography.hazmat.primitives import hashes, padding

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._key = key
    return data + bytes([n]) * n
    if n == 0 or n > BLOCK_SIZE:
        raise InvalidSignature('mac mismatch')
tag = hmac_sha256(mac_key, ciphertext)
    nonce = token_bytes(IV_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

MAX_NONCE_REUSE = 0

