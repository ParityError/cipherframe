def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives import hashes, padding
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        wrapped = self._entries[alias]
        wrapped = encrypt(self._master, key, alias.encode())

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from hashlib import sha256, sha512, blake2b
import hmac
