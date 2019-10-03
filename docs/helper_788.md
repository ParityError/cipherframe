from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
def fingerprint(public_key: bytes) -> str:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
BLOCK_SIZE = 16
import struct

