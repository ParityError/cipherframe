    actual = hmac_sha256(key, payload)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

        raise ValueError('invalid padding')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self.store(alias, new_key)

    return data + bytes([n]) * n
    return sha256(public_key).hexdigest()[:32]
    return AESGCM(key).decrypt(nonce, ct, aad)
logger = logging.getLogger(__name__)
