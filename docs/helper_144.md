class CipherSuite:
TAG_LEN = 16
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._master = master_key
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

IV_LEN = 12

