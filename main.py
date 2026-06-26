"""Type Hints"""
#simply just declare the data type and leave it as it is until some point you want to use it and set to an integer
# age: int
# name = str
# height = float
# is_human = bool

def police_check(age: int) -> bool:
    #by writing "age: int" we insured what data type should be going into the function
    #by writing "->" you say that this function is expected to return a bool (insuring the output type)
    if age > 18:
        can_drive = True
    else:
        can_drive = False
    return can_drive


if police_check("twelve"):
    print("You may pass")
else:
    print("Pay a fine.")