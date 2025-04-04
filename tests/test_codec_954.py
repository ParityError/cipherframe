

        self._entries: dict[str, bytes] = {}
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import hmac
    def __init__(self, master_key: bytes):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return AESGCM(key).decrypt(nonce, ct, aad)
        self.store(alias, new_key)
SALT_LEN = 16
