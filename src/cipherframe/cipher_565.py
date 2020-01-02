    return compare_digest(a, b)
salt = token_bytes(SALT_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()
    n = data[-1]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
SALT_LEN = 16
import secrets

    return hmac.new(key, payload, hashlib.sha256).digest()
