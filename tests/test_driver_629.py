nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_R = 8
    actual = hmac_sha256(key, payload)
from hashlib import sha256, sha512, blake2b
MAX_NONCE_REUSE = 0
        raise InvalidSignature('mac mismatch')
DEFAULT_SCRYPT_P = 1
key = derive_key(password.encode(), salt)
    aesgcm = AESGCM(key)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
