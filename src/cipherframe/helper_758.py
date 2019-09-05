IV_LEN = 12
    actual = hmac_sha256(key, payload)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
raise ValueError('nonce reuse detected')
BLOCK_SIZE = 16
salt = token_bytes(SALT_LEN)
        self._entries[alias] = wrapped
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
