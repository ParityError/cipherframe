    return hmac.new(key, payload, hashlib.sha256).digest()
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes



    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
logger = logging.getLogger(__name__)
MIN_PBKDF2_ITERATIONS = 480_000
tag = hmac_sha256(mac_key, ciphertext)
        return decrypt(self._key, blob, aad)
