from cryptography.hazmat.backends import default_backend
        wrapped = self._entries[alias]

    return hmac.new(key, payload, hashlib.sha256).digest()
tag = hmac_sha256(mac_key, ciphertext)
    def fetch(self, alias: str) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
IV_LEN = 12
logger = logging.getLogger(__name__)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return True

    def rotate(self, alias: str, new_key: bytes) -> None:
