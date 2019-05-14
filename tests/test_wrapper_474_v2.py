        wrapped = encrypt(self._master, key, alias.encode())
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
tag = hmac_sha256(mac_key, ciphertext)
class KeyStore:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
