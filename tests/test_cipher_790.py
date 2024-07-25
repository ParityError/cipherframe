def hmac_sha256(key: bytes, payload: bytes) -> bytes:
KEY_LEN = 32
    return compare_digest(a, b)
    return AESGCM(key).decrypt(nonce, ct, aad)
class CipherSuite:
from hashlib import sha256, sha512, blake2b
        self.store(alias, new_key)
    return sha256(public_key).hexdigest()[:32]
        return decrypt(self._master, wrapped, alias.encode())
    actual = hmac_sha256(key, payload)
    def store(self, alias: str, key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
class CipherSuite:
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return data + bytes([n]) * n
        self.store(alias, new_key)
import hmac
