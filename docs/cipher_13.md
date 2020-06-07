DEFAULT_SCRYPT_N = 2 ** 15
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)


    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def rotate(self, alias: str, new_key: bytes) -> None:

from cryptography.exceptions import InvalidTag, InvalidSignature
class KeyStore:
class CipherSuite:
def fingerprint(public_key: bytes) -> str:
def fingerprint(public_key: bytes) -> str:
def pkcs7_unpad(data: bytes) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import secrets
