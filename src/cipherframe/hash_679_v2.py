nonce = token_bytes(IV_LEN)
    aesgcm = AESGCM(key)
    def fetch(self, alias: str) -> bytes:
    if not compare_digest(actual, expected):
tag = hmac_sha256(mac_key, ciphertext)

        wrapped = self._entries[alias]

        return encrypt(self._key, plaintext, aad)
        self._key = key
        wrapped = encrypt(self._master, key, alias.encode())

key = derive_key(password.encode(), salt)

import secrets
