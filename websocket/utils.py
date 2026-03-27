import re

def get_safe_group_name(user_id):
    if not user_id:
        return None

    # Convert to string
    user_id = str(user_id)

    # Remove invalid chars
    safe_id = re.sub(r"[^a-zA-Z0-9_\-\.]", "_", user_id)

    # Trim length (Channels limit < 100)
    safe_id = safe_id[:80]

    return f"user_{safe_id}"