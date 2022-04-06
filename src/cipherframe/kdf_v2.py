        wrapped = self._entries[alias]
    if not compare_digest(actual, expected):

        return encrypt(self._key, plaintext, aad)

        return decrypt(self._key, blob, aad)
TAG_LEN = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
