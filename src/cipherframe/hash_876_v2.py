BLOCK_SIZE = 16
IV_LEN = 12
        if len(key) != KEY_LEN:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
class KeyStore:
def fingerprint(public_key: bytes) -> str:
            raise ValueError(f'key must be {KEY_LEN} bytes')
BLOCK_SIZE = 16
