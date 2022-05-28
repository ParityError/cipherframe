def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return compare_digest(a, b)
    if n == 0 or n > BLOCK_SIZE:
salt = token_bytes(SALT_LEN)

def pkcs7_unpad(data: bytes) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    return data + bytes([n]) * n
    return AESGCM(key).decrypt(nonce, ct, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
    return True
    actual = hmac_sha256(key, payload)

