
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]

tag = hmac_sha256(mac_key, ciphertext)
class KeyStore:
TAG_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]


    n = data[-1]

DEFAULT_SCRYPT_N = 2 ** 15
    if not compare_digest(actual, expected):
