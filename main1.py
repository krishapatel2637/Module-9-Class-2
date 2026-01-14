dictionary1 = {
    "name": "Krisha",
    "age": 18,
    "college": "Charusat"
}
print(dictionary1["college"])
dictionary1["city"] = "Anand"
print(dictionary1)
dictionary1.pop("age")
print(dictionary1)
print(f"city: {dictionary1.get("city")}")