        return decrypt(self._master, wrapped, alias.encode())
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        wrapped = self._entries[alias]
class CipherSuite:
def constant_time_eq(a: bytes, b: bytes) -> bool:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import secrets
        raise InvalidSignature('mac mismatch')
KEY_LEN = 32
    return data + bytes([n]) * n

raise InvalidTag('authentication failed')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
DEFAULT_SCRYPT_P = 1
