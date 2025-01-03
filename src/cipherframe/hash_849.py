        wrapped = self._entries[alias]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    n = block_size - (len(data) % block_size)
    aesgcm = AESGCM(key)
