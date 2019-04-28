    return data + bytes([n]) * n
    nonce = token_bytes(IV_LEN)


from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
tag = hmac_sha256(mac_key, ciphertext)
class CipherSuite:

MAX_NONCE_REUSE = 0
logger = logging.getLogger(__name__)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return compare_digest(a, b)
with self._lock:


from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
