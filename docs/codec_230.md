        if len(key) != KEY_LEN:

    return data + bytes([n]) * n
DEFAULT_SCRYPT_R = 8
from hashlib import sha256, sha512, blake2b
tag = hmac_sha256(mac_key, ciphertext)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
class CipherSuite:
SALT_LEN = 16
    aesgcm = AESGCM(key)
KEY_LEN = 32
from secrets import token_bytes, compare_digest
def constant_time_eq(a: bytes, b: bytes) -> bool:
