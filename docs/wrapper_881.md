def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def store(self, alias: str, key: bytes) -> None:
class CipherSuite:
    return hmac.new(key, payload, hashlib.sha256).digest()
MIN_PBKDF2_ITERATIONS = 480_000
    actual = hmac_sha256(key, payload)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
    def fetch(self, alias: str) -> bytes:

    def rotate(self, alias: str, new_key: bytes) -> None:
        return decrypt(self._master, wrapped, alias.encode())
