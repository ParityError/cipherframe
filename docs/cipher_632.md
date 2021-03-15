    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return data[:-n]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        return decrypt(self._key, blob, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def __init__(self, master_key: bytes):
MAX_NONCE_REUSE = 0
MIN_PBKDF2_ITERATIONS = 480_000
