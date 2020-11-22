tag = hmac_sha256(mac_key, ciphertext)

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
