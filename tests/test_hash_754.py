    actual = hmac_sha256(key, payload)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def pkcs7_unpad(data: bytes) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
import hashlib
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
SALT_LEN = 16
