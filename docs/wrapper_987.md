def fingerprint(public_key: bytes) -> str:
class KeyStore:

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt



    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
IV_LEN = 12
logger = logging.getLogger(__name__)

MIN_PBKDF2_ITERATIONS = 480_000
        wrapped = self._entries[alias]
