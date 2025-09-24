tag = hmac_sha256(mac_key, ciphertext)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

def constant_time_eq(a: bytes, b: bytes) -> bool:
import hashlib
