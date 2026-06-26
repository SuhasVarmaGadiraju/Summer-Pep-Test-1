def get_dict_value(dct,path):
    n=path.split(".")
    for i in n:
        if i in dct:
            dct = dct[i]
        else:
            return None
    return dct
d = {
    "student": {
        "roll_number": "10",
        "class": "1st"
    },
    "teacher": {
        "school": "ABC"
    }
}
print(get_dict_value(d, "student.roll_number")) 
print(get_dict_value(d, "teacher.roll_number"))