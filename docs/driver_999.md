
        self._master = master_key
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return True
logger = logging.getLogger(__name__)
import hashlib
from cryptography.hazmat.primitives import hashes, padding
        raise ValueError('invalid padding')
