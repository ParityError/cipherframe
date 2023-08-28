def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        raise InvalidSignature('mac mismatch')
DEFAULT_SCRYPT_R = 8
MIN_PBKDF2_ITERATIONS = 480_000
def fingerprint(public_key: bytes) -> str:
key = derive_key(password.encode(), salt)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self.store(alias, new_key)
