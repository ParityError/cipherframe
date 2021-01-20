    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

        wrapped = encrypt(self._master, key, alias.encode())
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.backends import default_backend
logger = logging.getLogger(__name__)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
KEY_LEN = 32
tag = hmac_sha256(mac_key, ciphertext)
def fingerprint(public_key: bytes) -> str:
        self._key = key
nonce = token_bytes(IV_LEN)
class KeyStore:
TAG_LEN = 16
    if not compare_digest(actual, expected):
    return kdf.derive(password)
tag = hmac_sha256(mac_key, ciphertext)
