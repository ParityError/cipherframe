def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    aesgcm = AESGCM(key)
class KeyStore:
    def __init__(self, key: bytes):
    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_R = 8
    if not compare_digest(actual, expected):
