from secrets import token_bytes, compare_digest
    if not compare_digest(actual, expected):
        self._key = key

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return AESGCM(key).decrypt(nonce, ct, aad)
