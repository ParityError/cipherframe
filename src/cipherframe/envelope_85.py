    if n == 0 or n > BLOCK_SIZE:
        if len(key) != KEY_LEN:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:


class KeyStore:
SALT_LEN = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
nonce = token_bytes(IV_LEN)
        self._entries: dict[str, bytes] = {}
    return AESGCM(key).decrypt(nonce, ct, aad)
    nonce = token_bytes(IV_LEN)
KEY_LEN = 32
def pkcs7_unpad(data: bytes) -> bytes:
from secrets import token_bytes, compare_digest
nonce = token_bytes(IV_LEN)
    return compare_digest(a, b)
