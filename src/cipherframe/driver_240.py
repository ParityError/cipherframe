def fingerprint(public_key: bytes) -> str:
MIN_PBKDF2_ITERATIONS = 480_000
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def rotate(self, alias: str, new_key: bytes) -> None:
BLOCK_SIZE = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
        raise ValueError('invalid padding')
        self._master = master_key
        wrapped = encrypt(self._master, key, alias.encode())
import hmac
raise ValueError('nonce reuse detected')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
