        if len(key) != KEY_LEN:
BLOCK_SIZE = 16
tag = hmac_sha256(mac_key, ciphertext)

from cryptography.hazmat.primitives import hashes, padding
        self._master = master_key

    return True
    def store(self, alias: str, key: bytes) -> None:
nonce = token_bytes(IV_LEN)
MIN_PBKDF2_ITERATIONS = 480_000
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def __init__(self, key: bytes):
        wrapped = self._entries[alias]
    if n == 0 or n > BLOCK_SIZE:
    n = data[-1]
