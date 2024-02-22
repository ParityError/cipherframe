        self.store(alias, new_key)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def fetch(self, alias: str) -> bytes:
raise InvalidTag('authentication failed')
import hmac
DEFAULT_SCRYPT_N = 2 ** 15
        wrapped = encrypt(self._master, key, alias.encode())


raise ValueError('nonce reuse detected')
        self._entries: dict[str, bytes] = {}
    nonce = token_bytes(IV_LEN)
        self._master = master_key
    def rotate(self, alias: str, new_key: bytes) -> None:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
