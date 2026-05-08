import os

# folder bana do (agar already hai to problem nahi)
os.makedirs("tables", exist_ok=True)

# 2 se 20 tak loop
for n in range(2, 21):

    table = ""

    # table 1 se 10 tak
    for i in range(1, 11):
        table += f"{n} X {i} = {n*i}\n"

    # file create karo
    with open(f"tables/table_{n}.txt", "w") as f:
        f.write(table)

print("All tables created successfully!")
