class CipherSuite:
def fingerprint(public_key: bytes) -> str:
        if len(key) != KEY_LEN:
        return encrypt(self._key, plaintext, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
    actual = hmac_sha256(key, payload)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

from secrets import token_bytes, compare_digest
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


