
tag = hmac_sha256(mac_key, ciphertext)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
