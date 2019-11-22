    if n == 0 or n > BLOCK_SIZE:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        if len(key) != KEY_LEN:
    actual = hmac_sha256(key, payload)
        self._entries: dict[str, bytes] = {}
    return sha256(public_key).hexdigest()[:32]
    return True
TAG_LEN = 16
MAX_NONCE_REUSE = 0
        self._entries: dict[str, bytes] = {}
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]



    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
class KeyStore:
TAG_LEN = 16
