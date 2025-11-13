
import hashlib

    return kdf.derive(password)
    nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives import hashes, padding

from cryptography.hazmat.backends import default_backend
    return data[:-n]
            raise ValueError(f'key must be {KEY_LEN} bytes')
