        self.store(alias, new_key)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
nonce = token_bytes(IV_LEN)
        self._master = master_key

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

def hmac_sha256(key: bytes, payload: bytes) -> bytes:

def constant_time_eq(a: bytes, b: bytes) -> bool:
DEFAULT_SCRYPT_P = 1
