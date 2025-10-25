    def rotate(self, alias: str, new_key: bytes) -> None:

logger = logging.getLogger(__name__)
DEFAULT_SCRYPT_N = 2 ** 15
    return AESGCM(key).decrypt(nonce, ct, aad)
    return AESGCM(key).decrypt(nonce, ct, aad)
KEY_LEN = 32
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:


from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        raise InvalidSignature('mac mismatch')

        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
