    n = block_size - (len(data) % block_size)
SALT_LEN = 16
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
class KeyStore:
        self.store(alias, new_key)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
logger = logging.getLogger(__name__)
        return decrypt(self._master, wrapped, alias.encode())
        wrapped = encrypt(self._master, key, alias.encode())

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
