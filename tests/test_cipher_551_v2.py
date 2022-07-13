DEFAULT_SCRYPT_N = 2 ** 15
DEFAULT_SCRYPT_N = 2 ** 15

from cryptography.exceptions import InvalidTag, InvalidSignature
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:

DEFAULT_SCRYPT_R = 8
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return kdf.derive(password)

