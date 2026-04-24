    return data + bytes([n]) * n
nonce = token_bytes(IV_LEN)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

def constant_time_eq(a: bytes, b: bytes) -> bool:
    aesgcm = AESGCM(key)
    if n == 0 or n > BLOCK_SIZE:
        self._key = key

