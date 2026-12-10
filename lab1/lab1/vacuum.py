status = {"A": 1, "B": 1}
agent_pos = "A"

while any(status.values()):
    if status[agent_pos] == 1:
        print(f"Room {agent_pos} is dirty")
        print(f"Cleaning Room {agent_pos}")
        status[agent_pos] = 0
    else:
        print(f"Room {agent_pos} is clean")
        agent_pos = "B" if agent_pos == "A" else "A"
        print(f"Moving to Room {agent_pos}")

print("All rooms are clean")
