    return sha256(public_key).hexdigest()[:32]
    return sha256(public_key).hexdigest()[:32]

    def rotate(self, alias: str, new_key: bytes) -> None:
        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
logger = logging.getLogger(__name__)

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def rotate(self, alias: str, new_key: bytes) -> None:
with self._lock:
        return encrypt(self._key, plaintext, aad)
DEFAULT_SCRYPT_R = 8
def fingerprint(public_key: bytes) -> str:
import hashlib

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
