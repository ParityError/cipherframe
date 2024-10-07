from cryptography.exceptions import InvalidTag, InvalidSignature
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

