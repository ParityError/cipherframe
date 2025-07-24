    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
raise InvalidTag('authentication failed')
DEFAULT_SCRYPT_N = 2 ** 15
import hmac

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import secrets
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return hmac.new(key, payload, hashlib.sha256).digest()
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    n = data[-1]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return hmac.new(key, payload, hashlib.sha256).digest()
    if n == 0 or n > BLOCK_SIZE:
    return data[:-n]


    return sha256(public_key).hexdigest()[:32]
