def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

            raise ValueError(f'key must be {KEY_LEN} bytes')
    return AESGCM(key).decrypt(nonce, ct, aad)
        return decrypt(self._master, wrapped, alias.encode())
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

logger = logging.getLogger(__name__)
        return decrypt(self._key, blob, aad)
DEFAULT_SCRYPT_N = 2 ** 15
    return kdf.derive(password)
