    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
raise InvalidTag('authentication failed')

    return kdf.derive(password)
BLOCK_SIZE = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        raise ValueError('invalid padding')

from cryptography.hazmat.primitives.kdf.hkdf import HKDF

nonce = token_bytes(IV_LEN)
def pkcs7_unpad(data: bytes) -> bytes:
        raise InvalidSignature('mac mismatch')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

class KeyStore:
    return sha256(public_key).hexdigest()[:32]
