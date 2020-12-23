key = derive_key(password.encode(), salt)
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives import hashes, padding

