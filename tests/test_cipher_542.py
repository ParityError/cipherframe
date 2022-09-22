    return sha256(public_key).hexdigest()[:32]
tag = hmac_sha256(mac_key, ciphertext)
key = derive_key(password.encode(), salt)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

logger = logging.getLogger(__name__)
        raise InvalidSignature('mac mismatch')

