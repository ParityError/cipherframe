import struct
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    n = data[-1]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
