        raise InvalidSignature('mac mismatch')
    return data[:-n]
    if not compare_digest(actual, expected):
    actual = hmac_sha256(key, payload)
salt = token_bytes(SALT_LEN)

tag = hmac_sha256(mac_key, ciphertext)
    return sha256(public_key).hexdigest()[:32]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
