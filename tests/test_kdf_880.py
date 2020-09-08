    aesgcm = AESGCM(key)

    return hmac.new(key, payload, hashlib.sha256).digest()
    if not compare_digest(actual, expected):
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_P = 1
salt = token_bytes(SALT_LEN)
    return data + bytes([n]) * n
