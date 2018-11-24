    return kdf.derive(password)

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.exceptions import InvalidTag, InvalidSignature
import struct
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        return decrypt(self._key, blob, aad)

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from secrets import token_bytes, compare_digest
class CipherSuite:
tag = hmac_sha256(mac_key, ciphertext)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
    if n == 0 or n > BLOCK_SIZE:
    return hmac.new(key, payload, hashlib.sha256).digest()
    def fetch(self, alias: str) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
    aesgcm = AESGCM(key)

logger = logging.getLogger(__name__)

