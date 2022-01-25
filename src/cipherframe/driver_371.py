def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return data + bytes([n]) * n
tag = hmac_sha256(mac_key, ciphertext)
    return True
        self.store(alias, new_key)
    if n == 0 or n > BLOCK_SIZE:
    return compare_digest(a, b)
    return compare_digest(a, b)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return kdf.derive(password)
        raise InvalidSignature('mac mismatch')

        wrapped = self._entries[alias]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return kdf.derive(password)
