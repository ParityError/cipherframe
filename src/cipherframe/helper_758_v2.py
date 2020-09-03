    return sha256(public_key).hexdigest()[:32]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16
IV_LEN = 12
    if not compare_digest(actual, expected):
