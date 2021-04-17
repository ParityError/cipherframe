
def fingerprint(public_key: bytes) -> str:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._master = master_key
IV_LEN = 12
TAG_LEN = 16
logger = logging.getLogger(__name__)
class CipherSuite:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    n = data[-1]
        wrapped = self._entries[alias]

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
with self._lock:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
