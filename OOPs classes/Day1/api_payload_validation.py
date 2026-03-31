def validate_payload(payload, required_fields):
    for field in required_fields:
        if field not in payload:
            return False
        if payload[field] == "":
            return False
    return True


p1 = {"event": "click", "user_id": "u123", "timestamp": "2024-01-01"}
required1 = ["event", "user_id", "timestamp"]
print(validate_payload(p1, required1))
p2 = {"event": "click", "user_id": "", "timestamp": "2024-01-01"}
required2 = ["event", "user_id", "timestamp"]
p3 = {"event": "click"}
required3 = ["event", "user_id", "timestamp"]
print(validate_payload(p2, required2))
print(validate_payload(p3, required3))