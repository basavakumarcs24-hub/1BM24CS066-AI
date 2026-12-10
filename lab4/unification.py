import itertools

# Helper operators for conditional and biconditional logic
def implies(antecedent, consequent):
    return (not antecedent) or consequent

def iff(left, right):
    return left == right


# Part 2(a): Generate truth table for basic logical connectives
print("Q2(a) - TRUTH TABLE")
print("=" * 88)
headers = ["P", "Q", "NOT P", "P AND Q", "P OR Q", "P -> Q", "Q -> P", "P <-> Q"]
print("\t".join(headers))

for p_val, q_val in itertools.product((True, False), repeat=2):
    row = [
        p_val,
        q_val,
        not p_val,
        p_val and q_val,
        p_val or q_val,
        implies(p_val, q_val),
        implies(q_val, p_val),
        iff(p_val, q_val),
    ]
    print("\t".join(str(item) for item in row))


# Evaluate whether a knowledge base logically entails a target query across all truth assignments
def verify_entailment(atoms, rules, goal):
    is_entailed = True
    print("\nEvaluating truth assignments:")

    for assignment in itertools.product((True, False), repeat=len(atoms)):
        world = dict(zip(atoms, assignment))
        kb_satisfied = all(rule(world) for rule in rules)
        goal_satisfied = goal(world)

        print(f"{world} -> KB: {kb_satisfied} | Query: {goal_satisfied}")

        # If every rule holds in this assignment but the goal fails, entailment does not hold
        if kb_satisfied and not goal_satisfied:
            is_entailed = False

    return is_entailed


# Part 2(b): Weather and traffic scenario
# Atoms: R (Raining), W (Wet road), A (Accidents occur)
print("\n\nQ2(b) - RAIN AND ACCIDENTS")
print("=" * 50)

weather_kb = [
    lambda state: implies(state["R"], state["W"]),  # Rain causes wet roads
    lambda state: implies(state["W"], state["A"]),  # Wet roads lead to accidents
    lambda state: state["R"],                       # Fact: It is currently raining
]

accidents_entailed = verify_entailment(
    atoms=["R", "W", "A"],
    rules=weather_kb,
    goal=lambda state: state["A"],
)

if accidents_entailed:
    print("\nConclusion: Accidents may occur.")
    print("Knowledge Base entails A.")
else:
    print("\nConclusion: Accidents cannot be inferred.")


# Part 2(c): Academic progression scenario
# Atoms: S (Studies), P (Passes exam), D (Earns degree)
print("\n\nQ2(c) - STUDENT GETS A DEGREE")
print("=" * 50)

academic_kb = [
    lambda state: implies(state["S"], state["P"]),  # Studying leads to passing
    lambda state: implies(state["P"], state["D"]),  # Passing leads to a degree
    lambda state: state["S"],                       # Fact: The student studies
]

degree_entailed = verify_entailment(
    atoms=["S", "P", "D"],
    rules=academic_kb,
    goal=lambda state: state["D"],
)

if degree_entailed:
    print("\nConclusion: Student gets a degree.")
    print("Knowledge Base entails D.")
else:
    print("\nConclusion: Earning a degree cannot be inferred.")
