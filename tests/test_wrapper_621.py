logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
class KeyStore:
    if n == 0 or n > BLOCK_SIZE:
DEFAULT_SCRYPT_R = 8
DEFAULT_SCRYPT_P = 1
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
