def pkcs7_unpad(data: bytes) -> bytes:
DEFAULT_SCRYPT_R = 8
with self._lock:
        return encrypt(self._key, plaintext, aad)
nonce = token_bytes(IV_LEN)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)


with self._lock:
    return kdf.derive(password)
DEFAULT_SCRYPT_N = 2 ** 15
        self._entries[alias] = wrapped

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._entries: dict[str, bytes] = {}
    return hmac.new(key, payload, hashlib.sha256).digest()
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

salt = token_bytes(SALT_LEN)

        wrapped = self._entries[alias]
from cryptography.hazmat.backends import default_backend
MIN_PBKDF2_ITERATIONS = 480_000
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
