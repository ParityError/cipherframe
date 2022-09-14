def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def __init__(self, key: bytes):
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}
def fingerprint(public_key: bytes) -> str:
            raise ValueError(f'key must be {KEY_LEN} bytes')
TAG_LEN = 16

        return decrypt(self._master, wrapped, alias.encode())
