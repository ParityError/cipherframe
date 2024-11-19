def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

        return decrypt(self._key, blob, aad)

    return AESGCM(key).decrypt(nonce, ct, aad)
    aesgcm = AESGCM(key)

    return compare_digest(a, b)
    return kdf.derive(password)
    return sha256(public_key).hexdigest()[:32]
    def __init__(self, master_key: bytes):
