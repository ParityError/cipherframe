
import struct
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
tag = hmac_sha256(mac_key, ciphertext)
