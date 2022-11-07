    return hmac.new(key, payload, hashlib.sha256).digest()
DEFAULT_SCRYPT_N = 2 ** 15
    return True
        raise InvalidSignature('mac mismatch')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
IV_LEN = 12
with self._lock:
        self._master = master_key
        return encrypt(self._key, plaintext, aad)
    n = block_size - (len(data) % block_size)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
MAX_NONCE_REUSE = 0
        raise ValueError('invalid padding')
nonce = token_bytes(IV_LEN)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    aesgcm = AESGCM(key)
