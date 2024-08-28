def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self.store(alias, new_key)

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
TAG_LEN = 16
