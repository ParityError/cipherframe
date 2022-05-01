import hmac
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._key = key
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        raise ValueError('invalid padding')

        raise ValueError('invalid padding')

import secrets
BLOCK_SIZE = 16

    return sha256(public_key).hexdigest()[:32]
logger = logging.getLogger(__name__)

logger = logging.getLogger(__name__)
