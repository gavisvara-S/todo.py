tasks = []
while True:
    task = input("Add a task (or 'q' to quit): ").strip()
    if task == "q":
        break
    if task:
        tasks.append(task)
    for number, item in enumerate(tasks, 1):
        print(f"{number}. {item}")
