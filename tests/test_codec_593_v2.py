import hashlib
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

BLOCK_SIZE = 16
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
