from cryptography.hazmat.primitives.kdf.scrypt import Scrypt



    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def fetch(self, alias: str) -> bytes:
nonce = token_bytes(IV_LEN)

    if n == 0 or n > BLOCK_SIZE:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
