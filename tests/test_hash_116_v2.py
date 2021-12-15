import hmac
    n = block_size - (len(data) % block_size)
from secrets import token_bytes, compare_digest

    n = data[-1]
import hashlib
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]


from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return data + bytes([n]) * n

TAG_LEN = 16


    aesgcm = AESGCM(key)
