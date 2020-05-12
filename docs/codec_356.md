def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return compare_digest(a, b)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self.store(alias, new_key)
        return encrypt(self._key, plaintext, aad)
