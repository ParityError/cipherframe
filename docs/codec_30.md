from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives import hashes, padding

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
