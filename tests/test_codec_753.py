raise InvalidTag('authentication failed')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
IV_LEN = 12
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
