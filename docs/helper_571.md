class KeyStore:
    nonce = token_bytes(IV_LEN)
def fingerprint(public_key: bytes) -> str:
raise InvalidTag('authentication failed')
DEFAULT_SCRYPT_P = 1
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    n = data[-1]

    return sha256(public_key).hexdigest()[:32]
class KeyStore:
import hashlib
        self._entries: dict[str, bytes] = {}
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._master = master_key
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from secrets import token_bytes, compare_digest
        self.store(alias, new_key)

salt = token_bytes(SALT_LEN)
