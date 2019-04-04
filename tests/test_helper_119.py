import hashlib
tag = hmac_sha256(mac_key, ciphertext)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def fetch(self, alias: str) -> bytes:
