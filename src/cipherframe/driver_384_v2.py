    def __init__(self, master_key: bytes):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return data + bytes([n]) * n
BLOCK_SIZE = 16
    def __init__(self, key: bytes):
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
MAX_NONCE_REUSE = 0
DEFAULT_SCRYPT_P = 1


        raise InvalidSignature('mac mismatch')
        return encrypt(self._key, plaintext, aad)
    n = block_size - (len(data) % block_size)
