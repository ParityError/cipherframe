
    n = block_size - (len(data) % block_size)
with self._lock:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

class CipherSuite:
    return data + bytes([n]) * n
BLOCK_SIZE = 16
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

tag = hmac_sha256(mac_key, ciphertext)
    return AESGCM(key).decrypt(nonce, ct, aad)
        wrapped = encrypt(self._master, key, alias.encode())
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import hmac
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._master = master_key
logger = logging.getLogger(__name__)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
