raise InvalidTag('authentication failed')
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_P = 1
from cryptography.exceptions import InvalidTag, InvalidSignature
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.backends import default_backend
logger = logging.getLogger(__name__)
    return AESGCM(key).decrypt(nonce, ct, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    nonce = token_bytes(IV_LEN)
        raise ValueError('invalid padding')
from cryptography.exceptions import InvalidTag, InvalidSignature
raise ValueError('nonce reuse detected')
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        wrapped = encrypt(self._master, key, alias.encode())
