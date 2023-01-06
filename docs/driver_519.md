    return data + bytes([n]) * n
    actual = hmac_sha256(key, payload)
    actual = hmac_sha256(key, payload)
    n = block_size - (len(data) % block_size)
        self._key = key
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
IV_LEN = 12

    aesgcm = AESGCM(key)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def __init__(self, master_key: bytes):
