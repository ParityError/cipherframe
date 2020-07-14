        self._master = master_key

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

        return decrypt(self._key, blob, aad)

        raise InvalidSignature('mac mismatch')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
key = derive_key(password.encode(), salt)

def fingerprint(public_key: bytes) -> str:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
MIN_PBKDF2_ITERATIONS = 480_000
