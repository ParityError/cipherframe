def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.backends import default_backend

    return AESGCM(key).decrypt(nonce, ct, aad)
from hashlib import sha256, sha512, blake2b
DEFAULT_SCRYPT_N = 2 ** 15
        if len(key) != KEY_LEN:
