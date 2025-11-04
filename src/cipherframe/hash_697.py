    def __init__(self, master_key: bytes):

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
nonce = token_bytes(IV_LEN)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        raise ValueError('invalid padding')
    n = data[-1]
        self._master = master_key
    return data + bytes([n]) * n

        wrapped = self._entries[alias]
    n = block_size - (len(data) % block_size)
