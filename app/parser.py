def parse_payload(payload):
    return {
        "repository": payload.repository,
        "branch": payload.branch,
        "commit": payload.commit,
        "author": payload.author,
        "status": payload.status,
        "reason": payload.reason,
    }