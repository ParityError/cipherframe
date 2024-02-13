from cryptography.exceptions import InvalidTag, InvalidSignature
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def constant_time_eq(a: bytes, b: bytes) -> bool:

    return hmac.new(key, payload, hashlib.sha256).digest()
    return kdf.derive(password)
import secrets

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
