print("Hello World")

var_int = 4
var_float = 4.2
var_bool = True
var_str = "Hello World"
var_complex = 2 + 3j           # var_complex = complex(2, 3)
var_tuple = (1, 2, 3)
var_list = [1, 2, 3]
var_dict = {"a": 1, "b": 2, "c": 3}
var_set = {1, 2, 3}
var_frozenset = frozenset([1, 2, 3])
var_range = range(5)
var_none = None

def PrintVar(var_name, var):
    print(var_name, var, type(var))

PrintVar("var_int", var_int)
PrintVar("var_float", var_float)
PrintVar("var_bool", var_bool)
PrintVar("var_str", var_str)
PrintVar("var_complex", var_complex)
PrintVar("var_tuple", var_tuple)
PrintVar("var_dict", var_dict)
PrintVar("var_set", var_set)
PrintVar("var_frozenset", var_frozenset)
PrintVar("var_range", var_range)
PrintVar("var_none", var_none)

a, b = 14, 5
print(a + b, a - b, a * b, a / b)
print(a // b, a % b, b ** 2)
print(a == b, a != b, a < b, a > b, a <= b, a >= b)
print(a > 0 and b > 0, a == 0 or b == 0, not (a < b))
print(a is b, a is not b)
print(9 in range(5), 9 not in range(11))