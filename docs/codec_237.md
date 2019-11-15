    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return data + bytes([n]) * n
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
salt = token_bytes(SALT_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
key = derive_key(password.encode(), salt)
        raise InvalidSignature('mac mismatch')
    actual = hmac_sha256(key, payload)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_R = 8
