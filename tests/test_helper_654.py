    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._key = key
import hmac
MIN_PBKDF2_ITERATIONS = 480_000
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        self._key = key

MAX_NONCE_REUSE = 0
    nonce = token_bytes(IV_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
nonce = token_bytes(IV_LEN)
