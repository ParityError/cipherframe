DEFAULT_SCRYPT_N = 2 ** 15
TAG_LEN = 16

class CipherSuite:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MIN_PBKDF2_ITERATIONS = 480_000
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)
class CipherSuite:

def fingerprint(public_key: bytes) -> str:
