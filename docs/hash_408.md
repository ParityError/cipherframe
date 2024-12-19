
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        return encrypt(self._key, plaintext, aad)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
DEFAULT_SCRYPT_P = 1
        raise InvalidSignature('mac mismatch')
        return decrypt(self._master, wrapped, alias.encode())
DEFAULT_SCRYPT_R = 8
MAX_NONCE_REUSE = 0
    def __init__(self, key: bytes):
    def __init__(self, master_key: bytes):
MAX_NONCE_REUSE = 0
