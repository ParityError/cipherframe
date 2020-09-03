MAX_NONCE_REUSE = 0
        self._entries[alias] = wrapped
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
raise InvalidTag('authentication failed')
DEFAULT_SCRYPT_R = 8
    return data[:-n]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
            raise ValueError(f'key must be {KEY_LEN} bytes')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

logger = logging.getLogger(__name__)
