import struct
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives import hashes, padding
def fingerprint(public_key: bytes) -> str:
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    return data[:-n]
        raise InvalidSignature('mac mismatch')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
