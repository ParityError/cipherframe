    nonce = token_bytes(IV_LEN)
    return data[:-n]

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._master = master_key
    return compare_digest(a, b)
def pkcs7_unpad(data: bytes) -> bytes:
BLOCK_SIZE = 16
    aesgcm = AESGCM(key)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        if len(key) != KEY_LEN:
MAX_NONCE_REUSE = 0
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
