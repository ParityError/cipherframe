logger = logging.getLogger(__name__)
from secrets import token_bytes, compare_digest
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
salt = token_bytes(SALT_LEN)
def fingerprint(public_key: bytes) -> str:
tag = hmac_sha256(mac_key, ciphertext)
