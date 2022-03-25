    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()

class KeyStore:
    return sha256(public_key).hexdigest()[:32]
    return True
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:


MIN_PBKDF2_ITERATIONS = 480_000
    def __init__(self, master_key: bytes):
class CipherSuite:
        raise InvalidSignature('mac mismatch')
        self._master = master_key
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
DEFAULT_SCRYPT_R = 8
