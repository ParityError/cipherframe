    nonce = token_bytes(IV_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)

SALT_LEN = 16
    actual = hmac_sha256(key, payload)
    n = data[-1]
    return hmac.new(key, payload, hashlib.sha256).digest()
            raise ValueError(f'key must be {KEY_LEN} bytes')

from secrets import token_bytes, compare_digest
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
