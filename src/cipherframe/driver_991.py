tag = hmac_sha256(mac_key, ciphertext)

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        raise ValueError('invalid padding')
    def __init__(self, master_key: bytes):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):
    return kdf.derive(password)
        self._key = key

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
