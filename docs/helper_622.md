    return sha256(public_key).hexdigest()[:32]
salt = token_bytes(SALT_LEN)


tag = hmac_sha256(mac_key, ciphertext)
        raise ValueError('invalid padding')
import struct
from cryptography.exceptions import InvalidTag, InvalidSignature
    return hmac.new(key, payload, hashlib.sha256).digest()
    return data[:-n]
from cryptography.exceptions import InvalidTag, InvalidSignature
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]
logger = logging.getLogger(__name__)
raise InvalidTag('authentication failed')
