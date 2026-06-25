# import hmac
# import hashlib
# from fastapi import Header, HTTPException
# from app.core.constant import SECRET
# import time


# def verify_hmac(
#     x_signature: str = Header(...),
#     x_timestamp: str = Header(...),
#     x_hash: str = Header(...),
#     x_fileid: str = Header(...)
# ):

#     # prevent replay attack
#     current_time = int(time.time())
#     if abs(current_time - int(x_timestamp)) > 300:
#         raise HTTPException(status_code=401, detail="Request expired")

#     message = x_hash + x_timestamp

#     expected_signature = hmac.new(
#         SECRET.encode(),
#         message.encode(),
#         hashlib.sha256
#     ).hexdigest()

#     if not hmac.compare_digest(expected_signature, x_signature):
#         raise HTTPException(status_code=401, detail="Invalid signature")

#     return {
#         "fileID": x_fileid
#     }

# import hmac
# import hashlib
# from fastapi import HTTPException
# from app.core.constant import SECRET
# import time


# def verify_hmac(
#     file_bytes: bytes,
#     x_signature: str,
#     x_timestamp: str,
#     x_fileid: str
# ):

#     current_time = int(time.time())

#     if abs(current_time - int(x_timestamp)) > 300:
#         raise HTTPException(status_code=401, detail="Request expired")

#     message = x_fileid.encode() + file_bytes + x_timestamp.encode()

#     expected_signature = hmac.new(
#         SECRET.encode(),
#         message,
#         hashlib.sha256
#     ).hexdigest()

#     if not hmac.compare_digest(expected_signature, x_signature):
#         raise HTTPException(status_code=401, detail="Invalid signature")

#     return {
#         "fileID": x_fileid,
#         "file": file_bytes
#     }

#tester1
import hmac
import hashlib
import time
from fastapi import HTTPException
from app.core.constant import SECRET


def verify_hmac(
    file_bytes: bytes,
    x_signature: str,
    x_timestamp: str,
    x_fileid: str
):

    # validate timestamp format
    try:
        timestamp = int(x_timestamp)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid timestamp format")

    # prevent replay attack (5 minutes window)
    current_time = int(time.time())
    if abs(current_time - timestamp) > 300:
        raise HTTPException(status_code=401, detail="Request expired")

    # construct message exactly as spec
    message = x_fileid.encode() + file_bytes + x_timestamp.encode()

    expected_signature = hmac.new(
        SECRET.encode(),
        message,
        hashlib.sha256
    ).hexdigest()

    # secure comparison
    if not hmac.compare_digest(expected_signature, x_signature):
        raise HTTPException(status_code=401, detail="Invalid signature")

    return {
        "fileID": x_fileid
    }