from secrets import token_bytes, compare_digest
    def store(self, alias: str, key: bytes) -> None:
import hashlib
    def __init__(self, master_key: bytes):

from cryptography.hazmat.primitives import hashes, padding

MAX_NONCE_REUSE = 0

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    actual = hmac_sha256(key, payload)
def fingerprint(public_key: bytes) -> str:

