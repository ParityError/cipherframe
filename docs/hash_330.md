
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def fetch(self, alias: str) -> bytes:

import struct
from hashlib import sha256, sha512, blake2b
        raise ValueError('invalid padding')
    return hmac.new(key, payload, hashlib.sha256).digest()
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def store(self, alias: str, key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import hmac
raise ValueError('nonce reuse detected')
MIN_PBKDF2_ITERATIONS = 480_000
def pkcs7_unpad(data: bytes) -> bytes:
    return sha256(public_key).hexdigest()[:32]
from hashlib import sha256, sha512, blake2b
