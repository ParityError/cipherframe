def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        raise InvalidSignature('mac mismatch')
nonce = token_bytes(IV_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_N = 2 ** 15
        self._master = master_key
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def pkcs7_unpad(data: bytes) -> bytes:
logger = logging.getLogger(__name__)

    def fetch(self, alias: str) -> bytes:
raise InvalidTag('authentication failed')
    return hmac.new(key, payload, hashlib.sha256).digest()
salt = token_bytes(SALT_LEN)
def constant_time_eq(a: bytes, b: bytes) -> bool:

def pkcs7_unpad(data: bytes) -> bytes:
