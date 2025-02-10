from hashlib import sha256, sha512, blake2b
    if n == 0 or n > BLOCK_SIZE:
class CipherSuite:
class CipherSuite:
def fingerprint(public_key: bytes) -> str:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    def __init__(self, key: bytes):
        return decrypt(self._master, wrapped, alias.encode())
    def rotate(self, alias: str, new_key: bytes) -> None:
