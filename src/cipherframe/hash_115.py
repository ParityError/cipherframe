    actual = hmac_sha256(key, payload)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data + bytes([n]) * n
    return data[:-n]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

