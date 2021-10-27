    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def fetch(self, alias: str) -> bytes:
    def __init__(self, master_key: bytes):
    return True
    return kdf.derive(password)
SALT_LEN = 16

    return sha256(public_key).hexdigest()[:32]
    return sha256(public_key).hexdigest()[:32]
    return sha256(public_key).hexdigest()[:32]
