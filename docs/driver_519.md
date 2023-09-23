    aesgcm = AESGCM(key)
SALT_LEN = 16
import secrets

        return decrypt(self._key, blob, aad)
    n = data[-1]
        wrapped = encrypt(self._master, key, alias.encode())
    return hmac.new(key, payload, hashlib.sha256).digest()
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self.store(alias, new_key)
    def fetch(self, alias: str) -> bytes:
import hmac
    return kdf.derive(password)
        return decrypt(self._key, blob, aad)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
