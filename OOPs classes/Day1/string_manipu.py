def clean_endpoint(endpoint):
    new=endpoint.strip().lower()
    if not new.startswith("/"):
        new="/"+new
    return new
print(clean_endpoint("  /api/v1/users/  "))
print(clean_endpoint("  API/V1/USERS  "))
print(clean_endpoint("health"))


"""results = [
    {"test": "login",   "result": "passed"},
    {"test": "logout",  "result": "failed"},
    {"test": "signup",  "result": "passed"},
    {"test": "profile", "result": "skipped"},
    {"test": "payment", "result": "failed"},
    {"test": "search",  "result": "passed"},
]
    # return {"passed": 3, "failed": 2, "skipped": 1}"""

def count_results(results):
    freq={}
    for key in results:
        status=key['result']
        if status in freq:
            freq[status]+=1
        else:
            freq[status]=1
    return freq
result=[
    {"test": "login",   "result": "passed"},
    {"test": "logout",  "result": "failed"},
    {"test": "signup",  "result": "passed"},
    {"test": "profile", "result": "skipped"},
    {"test": "payment", "result": "failed"},
    {"test": "search",  "result": "passed"},
]
print(count_results(result))

def count_results(results):
    freq={}
    for key in results:
        status=key['result']
        freq[status]=freq.get(status,0)+1
    return freq

result=[
    {"test": "login",   "result": "passed"},
    {"test": "logout",  "result": "failed"},
    {"test": "signup",  "result": "passed"},
    {"test": "profile", "result": "skipped"},
    {"test": "payment", "result": "failed"},
    {"test": "search",  "result": "passed"},
]
print(count_results(result))



"""API payload validation"""



"""error finding
ogs = [
    "INFO  10:00:01 Server started",
    "INFO  10:00:05 Request received",
    "ERROR 10:00:06 SSLError: certificate expired",
    "INFO  10:00:07 Retry attempt 1",
    "ERROR 10:00:08 ConnectionTimeout: host unreachable",
    "ERROR 10:00:09 SSLError: certificate expired",
    "INFO  10:00:10 Request completed",
]
result = analyze_logs(logs)
print(result["error_lines"])    # 3 ERROR lines
print(result["unique_errors"])  # 2
```
**Plain English logic:**
```
create empty list for error_lines
create empty set for unique error types  ← hint: use a set, not a list

loop through each log line:
    if line starts with "ERROR":
        add to error_lines
        extract the error type (SSLError, ConnectionTimeout)
        add to unique set

return {"error_lines": ..., "unique_errors": count of unique set"""

def analyze_logs(logs):
    error_lines=[]
    unique=set()
    for line in logs:
        if line.startswith("ERROR"):
            error_lines.append(line)
            result=line.split()

            error_type=result[2]
            unique.add(error_type)

    return {
        "error_lines": error_lines,
        "unique_errors": len(unique)
    }
logs = [
    "INFO  10:00:01 Server started",
    "INFO  10:00:05 Request received",
    "ERROR 10:00:06 SSLError: certificate expired",
    "INFO  10:00:07 Retry attempt 1",
    "ERROR 10:00:08 ConnectionTimeout: host unreachable",
    "ERROR 10:00:09 SSLError: certificate expired",
    "INFO  10:00:10 Request completed",
]
print(analyze_logs(logs))