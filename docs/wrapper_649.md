raise ValueError('nonce reuse detected')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)
    return hmac.new(key, payload, hashlib.sha256).digest()

    return data + bytes([n]) * n
    nonce = token_bytes(IV_LEN)
    return kdf.derive(password)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    aesgcm = AESGCM(key)
    if not compare_digest(actual, expected):
