from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def fingerprint(public_key: bytes) -> str:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
