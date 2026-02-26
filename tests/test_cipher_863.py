    def store(self, alias: str, key: bytes) -> None:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
MAX_NONCE_REUSE = 0
def pkcs7_unpad(data: bytes) -> bytes:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
