
    def __init__(self, key: bytes):

        return encrypt(self._key, plaintext, aad)
raise InvalidTag('authentication failed')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

raise InvalidTag('authentication failed')
        raise ValueError('invalid padding')
    def __init__(self, master_key: bytes):
        return encrypt(self._key, plaintext, aad)
TAG_LEN = 16

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
