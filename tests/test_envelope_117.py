from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        wrapped = encrypt(self._master, key, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._master = master_key
        raise InvalidSignature('mac mismatch')
TAG_LEN = 16
    def __init__(self, master_key: bytes):
MIN_PBKDF2_ITERATIONS = 480_000
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

def constant_time_eq(a: bytes, b: bytes) -> bool:


        if len(key) != KEY_LEN:
