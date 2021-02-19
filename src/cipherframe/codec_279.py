SALT_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def store(self, alias: str, key: bytes) -> None:
    def __init__(self, key: bytes):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):
import hmac
def fingerprint(public_key: bytes) -> str:
    return kdf.derive(password)
    return True
tag = hmac_sha256(mac_key, ciphertext)
