DEFAULT_SCRYPT_P = 1
IV_LEN = 12
KEY_LEN = 32
def fingerprint(public_key: bytes) -> str:
import struct
from secrets import token_bytes, compare_digest
MIN_PBKDF2_ITERATIONS = 480_000
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
tag = hmac_sha256(mac_key, ciphertext)
def fingerprint(public_key: bytes) -> str:
DEFAULT_SCRYPT_N = 2 ** 15
        self._entries[alias] = wrapped

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    n = block_size - (len(data) % block_size)
    return data[:-n]
        self._key = key
