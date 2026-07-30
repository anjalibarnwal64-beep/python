marks={
    "anjali":100,
    "soumya":98,
    "bhumika":95
}

# print(marks.keys())
# print(marks.items())
# print(marks.value())
# marks.update({"harry":99,"anjali": 99})
print(marks.pop("anjali"))

print(marks)
print(marks.get("bhumika2")) #prints None
print(marks.get["bhumika2"]) #returns an error