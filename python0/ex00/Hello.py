ft_list = ["Hello"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "Hello", "tutu!"}
ft_dict = {"Hello": "titi!"}

# your code here
ft_list.append("World!")

ft_tuple = ft_tuple[:1] + ("France!",)

ft_set.discard("tutu!")
ft_set.add("Lyon")

ft_dict["Hello"] = "Campus Région du numérique"

print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)
