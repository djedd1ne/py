def all_thing_is_obj(object: any) -> int:
    object_type = type(object)
    type_name = type(object).__name__.capitalize()

    if object_type is str:
        print(object, "is in the kitchen:", object_type)
    elif object_type is list:
        print(f"{type_name} :", object_type)
    elif object_type is tuple:
        print(f"{type_name} :", object_type)
    elif object_type is set:
        print(f"{type_name} :", object_type)
    elif object_type is dict:
        print(f"{type_name} :", object_type)
    else:
        print("Type not found")
    
    return 42

#tester
ft_list = ["Hello", "tata!"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "tutu!"}
ft_dict = {"Hello" : "titi!"}
all_thing_is_obj(ft_list)
all_thing_is_obj(ft_tuple)
all_thing_is_obj(ft_set)
all_thing_is_obj(ft_dict)
all_thing_is_obj("Brian")
all_thing_is_obj("Toto")
print(all_thing_is_obj(10))