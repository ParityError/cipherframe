nonce = token_bytes(IV_LEN)
IV_LEN = 12
tag = hmac_sha256(mac_key, ciphertext)
    if n == 0 or n > BLOCK_SIZE:
        self._entries: dict[str, bytes] = {}
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
