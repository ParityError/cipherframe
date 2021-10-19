def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        raise ValueError('invalid padding')
nonce = token_bytes(IV_LEN)
    nonce = token_bytes(IV_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        return encrypt(self._key, plaintext, aad)

    def __init__(self, master_key: bytes):
    return True
