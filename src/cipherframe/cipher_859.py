    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import hmac
    n = block_size - (len(data) % block_size)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from secrets import token_bytes, compare_digest
from hashlib import sha256, sha512, blake2b
    return AESGCM(key).decrypt(nonce, ct, aad)
tag = hmac_sha256(mac_key, ciphertext)
DEFAULT_SCRYPT_N = 2 ** 15
DEFAULT_SCRYPT_N = 2 ** 15
    nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n
salt = token_bytes(SALT_LEN)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
class KeyStore:
