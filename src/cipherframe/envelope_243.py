    actual = hmac_sha256(key, payload)
    return kdf.derive(password)
BLOCK_SIZE = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
raise InvalidTag('authentication failed')
IV_LEN = 12
import struct
        self.store(alias, new_key)
from cryptography.exceptions import InvalidTag, InvalidSignature
    return kdf.derive(password)
    return sha256(public_key).hexdigest()[:32]


DEFAULT_SCRYPT_P = 1
DEFAULT_SCRYPT_R = 8
