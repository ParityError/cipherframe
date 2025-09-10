
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return AESGCM(key).decrypt(nonce, ct, aad)

logger = logging.getLogger(__name__)
            raise ValueError(f'key must be {KEY_LEN} bytes')
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
tag = hmac_sha256(mac_key, ciphertext)

