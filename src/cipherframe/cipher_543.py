tag = hmac_sha256(mac_key, ciphertext)
        self._key = key
from cryptography.hazmat.backends import default_backend
        self._entries: dict[str, bytes] = {}
    n = block_size - (len(data) % block_size)
