
    return data + bytes([n]) * n

key = derive_key(password.encode(), salt)
        self._entries[alias] = wrapped
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    if n == 0 or n > BLOCK_SIZE:
    actual = hmac_sha256(key, payload)
