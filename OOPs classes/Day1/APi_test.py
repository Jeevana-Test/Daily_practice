"""responses = [
    {"id": 1, "status": 200, "body": "ok"},
    {"id": 2, "status": 404, "body": "not found"},
    {"id": 3, "status": 200, "body": "ok"},
    {"id": 4, "status": 500, "body": "server error"},
    {"id": 5, "status": 201, "body": "created"},
]
# Task 1: return only responses where status == 200
def filter_success(responses):
    pass

# Task 2: return only responses where status >= 400 (these are errors)
def filter_errors(responses):
    pass

# Task 3: given a response dict, return True if 'body' key exists and is not empty
def has_body(response):
    pass"""
#
# def filter_success(responses):
#     for key in responses:
#         if key["status"] == 200:
#             print (key)
# response=[
#     {"id": 1, "status": 200, "body": "ok"},
#     {"id": 2, "status": 404, "body": "not found"},
#     {"id": 3, "status": 200, "body": "ok"},
#     {"id": 4, "status": 500, "body": "server error"},
#     {"id": 5, "status": 201, "body": "created"},
# ]
# filter_success(response)
# print("-------errors---------")
# def filter_errors(responses):
#     for key in responses:
#         if key["status"] >=400:
#             print(key)
# response1=[
#     {"id": 1, "status": 200, "body": "ok"},
#     {"id": 2, "status": 404, "body": "not found"},
#     {"id": 3, "status": 200, "body": "ok"},
#     {"id": 4, "status": 500, "body": "server error"},
#     {"id": 5, "status": 201, "body": "created"},
# ]
# filter_errors(response1)
#
# print("---key_exits----")
#
# def has_body(responses):
#     for keys in responses:
#         if 'body' in keys:
#             return True
#         return False
# response2=[
#     {"id": 1, "status": 200, "body": "ok"},
#     {"id": 2, "status": 404, "body": "not found"},
#     {"id": 3, "status": 200, "body": "ok"},
#     {"id": 4, "status": 500, "body": "server error"},
#     {"id": 5, "status": 201, "body": "created"},
# ]
# print(has_body(response2))
#
# print(has_body({"id":6,"status":"","output":""}))

"""Autoimation Level"""


def filter_success(responses):
    result_success=[]
    for r in responses:
        if r["status"] == 200:
            result_success.append(r)
    return result_success

def filter_errors(responses):
    result_errors=[]
    for e in responses:
        if e['status'] >= 400:
            result_errors.append(e)
    return result_errors

def has_body(responses):
    return 'body' in responses and responses['body'] != ""
response=[
    {"id": 1, "status": 200, "body": "ok"},
    {"id": 2, "status": 404, "body": "not found"},
    {"id": 3, "status": 200, "body": "ok"},
    {"id": 4, "status": 500, "body": "server error"},
    {"id": 5, "status": 201, "body": "created"},
]
print(filter_success(response))
print(filter_errors(response))
print(has_body(response[0]))
print(has_body({"id":0,"status":"fail"}))
print(has_body({"id":8,"body":""}))
