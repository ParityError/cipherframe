        wrapped = self._entries[alias]
class KeyStore:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    actual = hmac_sha256(key, payload)
key = derive_key(password.encode(), salt)
    def __init__(self, key: bytes):
