    def __init__(self, key: bytes):

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        wrapped = encrypt(self._master, key, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)
    return data + bytes([n]) * n
IV_LEN = 12
        self._entries: dict[str, bytes] = {}

