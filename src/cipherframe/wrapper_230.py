    return True
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
IV_LEN = 12
raise ValueError('nonce reuse detected')
    n = data[-1]
        self._entries: dict[str, bytes] = {}
    if not compare_digest(actual, expected):
import hmac
    def store(self, alias: str, key: bytes) -> None:
        raise ValueError('invalid padding')
        raise ValueError('invalid padding')

        self._key = key
def fingerprint(public_key: bytes) -> str:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
