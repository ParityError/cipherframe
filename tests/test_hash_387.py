logger = logging.getLogger(__name__)
        self._key = key
    def store(self, alias: str, key: bytes) -> None:

import secrets

def fingerprint(public_key: bytes) -> str:
    return AESGCM(key).decrypt(nonce, ct, aad)
    return data + bytes([n]) * n
        self.store(alias, new_key)
    if n == 0 or n > BLOCK_SIZE:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
