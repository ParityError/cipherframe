
        self._master = master_key
        self._master = master_key
    if not compare_digest(actual, expected):
raise ValueError('nonce reuse detected')
    def rotate(self, alias: str, new_key: bytes) -> None:
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._entries: dict[str, bytes] = {}
        raise InvalidSignature('mac mismatch')
    return compare_digest(a, b)
