ft_list = ["Hello", "tata!"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "tutu!"}
ft_dict = {"Hello": "titi!"}

# My code here
ft_list.insert(1, "World!")
ft_list.remove("tata!")

ft_tuple = (ft_tuple[0], "Germany!")

ft_set.remove("tutu!")
ft_set.add("Madrid!")

ft_dict["Hello"] = "42Heilbronn!"


print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)