
DEFAULT_SCRYPT_R = 8
IV_LEN = 12
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    return compare_digest(a, b)
    def __init__(self, master_key: bytes):
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._key = key
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        raise InvalidSignature('mac mismatch')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    n = block_size - (len(data) % block_size)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return data + bytes([n]) * n
