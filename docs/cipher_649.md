    return data[:-n]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return compare_digest(a, b)
    actual = hmac_sha256(key, payload)
from secrets import token_bytes, compare_digest

SALT_LEN = 16
    if not compare_digest(actual, expected):

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return True
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

