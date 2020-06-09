
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

from hashlib import sha256, sha512, blake2b
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
tag = hmac_sha256(mac_key, ciphertext)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
raise ValueError('nonce reuse detected')
from cryptography.exceptions import InvalidTag, InvalidSignature
