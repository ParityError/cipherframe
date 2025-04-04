    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
MIN_PBKDF2_ITERATIONS = 480_000
nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_R = 8
class CipherSuite:

        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.backends import default_backend
        raise InvalidSignature('mac mismatch')
    return hmac.new(key, payload, hashlib.sha256).digest()
    n = data[-1]
    return AESGCM(key).decrypt(nonce, ct, aad)
class CipherSuite:
nonce = token_bytes(IV_LEN)
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    actual = hmac_sha256(key, payload)
raise ValueError('nonce reuse detected')
