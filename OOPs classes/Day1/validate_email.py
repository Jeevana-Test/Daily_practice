# def validate_email(email):
#     if email =="":
#         return None
#     if '@' in email:
#         return True
#     else:
#         return False
# emi="jeevana@gmail.com"
# print(validate_email(emi))
# em2="jeevana.com"
# print(validate_email(em2))
# em3=""
# print(validate_email(em3))
#
# """interview style validate email"""
#
#
# def validate_email(email):
#     if email == "":
#         return False  # fix 1: what should this be?
#
#     if '@' in email:
#         # fix 2: find where @ is, then check if '.' exists AFTER that position
#         at_index = email.index('@')
#         remaining = email[at_index:]
#         if '.' in remaining:
#             return True
#         else:
#             return False
#     else:
#         return False
#
#
# # Test ALL these cases:
# print(validate_email("jeevana@gmail.com"))  # expect True
# print(validate_email("jeevana.com"))  # expect False
# print(validate_email(""))  # expect False
# print(validate_email("jeevana@gmailcom"))  # expect False ← your current code FAILS this
# print(validate_email("@.com"))  #true
#
# """       # also reject "@.com" — must have characters before @
#         # hint: check at_index > 0"""

def validate_email(email):
    if email =="":
        return False
    if '@' not in email:
        return False
    words=email.split('@')
    before=words[0]
    after=words[1]
    if len(before) == 0:
        return False
    if '.' not in after:
        return False
    return True
print(validate_email("jeevana@gmail.com"))
print(validate_email("@gmail.com"))
print(validate_email("gmailcom"))
print(validate_email(".com"))
print(validate_email(""))
print(validate_email("123.com"))