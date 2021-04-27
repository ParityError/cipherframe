from cryptography.hazmat.primitives import hashes, padding


def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    actual = hmac_sha256(key, payload)
