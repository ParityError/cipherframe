def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._key = key
    if n == 0 or n > BLOCK_SIZE:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def __init__(self, master_key: bytes):
    return data + bytes([n]) * n
        return encrypt(self._key, plaintext, aad)
    return sha256(public_key).hexdigest()[:32]

def pkcs7_unpad(data: bytes) -> bytes:
        if len(key) != KEY_LEN:
MAX_NONCE_REUSE = 0
raise InvalidTag('authentication failed')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self.store(alias, new_key)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
