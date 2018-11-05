        self._master = master_key
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    n = block_size - (len(data) % block_size)
    if not compare_digest(actual, expected):
    return AESGCM(key).decrypt(nonce, ct, aad)

BLOCK_SIZE = 16
    return kdf.derive(password)
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:


    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
