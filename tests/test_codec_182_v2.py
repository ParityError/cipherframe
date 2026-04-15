salt = token_bytes(SALT_LEN)
raise InvalidTag('authentication failed')
        raise InvalidSignature('mac mismatch')
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives import hashes, padding
MIN_PBKDF2_ITERATIONS = 480_000
raise InvalidTag('authentication failed')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import struct
    return hmac.new(key, payload, hashlib.sha256).digest()
