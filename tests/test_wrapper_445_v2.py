from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

    actual = hmac_sha256(key, payload)
import secrets
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return True
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
