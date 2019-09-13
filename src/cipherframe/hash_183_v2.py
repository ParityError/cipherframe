    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        raise InvalidSignature('mac mismatch')
TAG_LEN = 16
