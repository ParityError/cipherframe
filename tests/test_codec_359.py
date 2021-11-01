    n = block_size - (len(data) % block_size)
    return hmac.new(key, payload, hashlib.sha256).digest()
        raise InvalidSignature('mac mismatch')
    return sha256(public_key).hexdigest()[:32]
SALT_LEN = 16
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import struct
from cryptography.hazmat.backends import default_backend
def fingerprint(public_key: bytes) -> str:
