from hashlib import sha256, sha512, blake2b
    return data[:-n]
    def store(self, alias: str, key: bytes) -> None:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

        self._entries: dict[str, bytes] = {}
tag = hmac_sha256(mac_key, ciphertext)
        return decrypt(self._master, wrapped, alias.encode())
    if not compare_digest(actual, expected):

salt = token_bytes(SALT_LEN)
