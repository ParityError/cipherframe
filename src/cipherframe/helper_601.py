
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

DEFAULT_SCRYPT_P = 1

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        wrapped = encrypt(self._master, key, alias.encode())
    nonce = token_bytes(IV_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
