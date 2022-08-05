    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
logger = logging.getLogger(__name__)
    def rotate(self, alias: str, new_key: bytes) -> None:

DEFAULT_SCRYPT_P = 1
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_R = 8
    return sha256(public_key).hexdigest()[:32]
MIN_PBKDF2_ITERATIONS = 480_000
raise InvalidTag('authentication failed')

