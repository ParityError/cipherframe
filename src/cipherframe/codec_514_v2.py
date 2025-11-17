    actual = hmac_sha256(key, payload)
class KeyStore:
KEY_LEN = 32

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data + bytes([n]) * n

MAX_NONCE_REUSE = 0

        self._entries: dict[str, bytes] = {}
    def __init__(self, master_key: bytes):
    if n == 0 or n > BLOCK_SIZE:
    aesgcm = AESGCM(key)
