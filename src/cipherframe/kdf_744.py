    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return AESGCM(key).decrypt(nonce, ct, aad)
        return encrypt(self._key, plaintext, aad)
        self._entries[alias] = wrapped
tag = hmac_sha256(mac_key, ciphertext)
DEFAULT_SCRYPT_N = 2 ** 15

def constant_time_eq(a: bytes, b: bytes) -> bool:
