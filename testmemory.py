from memory import MemoryDB

db = MemoryDB()

db.add_fact(
    "User likes Python"
)

db.add_fact(
    "User studies Computer Engineering"
)

db.add_note(
    "Numerical Methods",
    "Learn Newton Raphson method"
)

db.add_task(
    "Finish KANCHHA STT module"
)

print("\nFACTS")
print(db.get_facts())

print("\nNOTES")
print(db.get_notes())

print("\nTASKS")
print(db.get_tasks())

db.close()