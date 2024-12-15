

import secrets
salt = token_bytes(SALT_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()
    return compare_digest(a, b)
DEFAULT_SCRYPT_P = 1
class KeyStore:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
