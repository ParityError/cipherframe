
    aesgcm = AESGCM(key)
        return decrypt(self._master, wrapped, alias.encode())
nonce = token_bytes(IV_LEN)
class KeyStore:
        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_R = 8
        wrapped = self._entries[alias]
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        return decrypt(self._key, blob, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return kdf.derive(password)
    return hmac.new(key, payload, hashlib.sha256).digest()
    return kdf.derive(password)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
