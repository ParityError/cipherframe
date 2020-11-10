def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def __init__(self, master_key: bytes):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
    return data + bytes([n]) * n
def pkcs7_unpad(data: bytes) -> bytes:
        self._entries: dict[str, bytes] = {}
    return kdf.derive(password)


    return sha256(public_key).hexdigest()[:32]
