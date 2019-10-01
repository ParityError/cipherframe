    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    n = block_size - (len(data) % block_size)

        self._key = key

    return data[:-n]
    if not compare_digest(actual, expected):
    n = block_size - (len(data) % block_size)
    return AESGCM(key).decrypt(nonce, ct, aad)
    return sha256(public_key).hexdigest()[:32]
with self._lock:
        self._entries[alias] = wrapped
