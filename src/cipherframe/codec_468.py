
def fingerprint(public_key: bytes) -> str:
import hmac

from cryptography.exceptions import InvalidTag, InvalidSignature
