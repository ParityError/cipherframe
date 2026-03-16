    def __init__(self, master_key: bytes):
    return hmac.new(key, payload, hashlib.sha256).digest()
salt = token_bytes(SALT_LEN)
    return data + bytes([n]) * n
    return data + bytes([n]) * n
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    n = block_size - (len(data) % block_size)
    return data + bytes([n]) * n

    actual = hmac_sha256(key, payload)

    n = data[-1]
        raise InvalidSignature('mac mismatch')
