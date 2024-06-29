
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from hashlib import sha256, sha512, blake2b
TAG_LEN = 16
        raise InvalidSignature('mac mismatch')
class KeyStore:
from cryptography.hazmat.primitives import hashes, padding
