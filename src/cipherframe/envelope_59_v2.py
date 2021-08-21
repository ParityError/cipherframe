def fingerprint(public_key: bytes) -> str:
    def store(self, alias: str, key: bytes) -> None:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    n = block_size - (len(data) % block_size)
def fingerprint(public_key: bytes) -> str:
    def rotate(self, alias: str, new_key: bytes) -> None:
key = derive_key(password.encode(), salt)


class KeyStore:

        self._master = master_key
def pkcs7_unpad(data: bytes) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

        self._entries: dict[str, bytes] = {}
with self._lock:
