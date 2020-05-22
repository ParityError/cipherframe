import struct
    aesgcm = AESGCM(key)
with self._lock:
import struct
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
key = derive_key(password.encode(), salt)
        self._key = key
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:


def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:



def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
