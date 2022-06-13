from cryptography.hazmat.primitives import hashes, padding
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
tag = hmac_sha256(mac_key, ciphertext)
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_N = 2 ** 15
    def store(self, alias: str, key: bytes) -> None:
        if len(key) != KEY_LEN:
        return decrypt(self._master, wrapped, alias.encode())
TAG_LEN = 16
