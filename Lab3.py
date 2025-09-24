def forward_chaining(facts, rules):
    """
    facts  = initial known facts (set of strings)
    rules  = list of (condition, conclusion) pairs
    The function applies rules repeatedly until no new facts can be added.
    """
    new_facts = set(facts)
    changed = True
    step = 1

    print("Starting facts:", facts)

    while changed:
        changed = False

        for cond, result in rules:

            if isinstance(cond, tuple):
                if all(c in new_facts for c in cond):
                    if result not in new_facts:
                        new_facts.add(result)
                        print(f"[Step {step}] Rule fired: IF {cond} THEN {result}")
                        step += 1
                        changed = True

            else:
                if cond in new_facts and result not in new_facts:
                    new_facts.add(result)
                    print(f"[Step {step}] Rule fired: IF {cond} THEN {result}")
                    step += 1
                    changed = True

    print("No more rules can be applied.\n")
    return new_facts
facts1 = {"has_fur", "eats_meat", "has_tawny_color", "has_dark_spots"}

rules = [
    ("has_fur", "is_mammal"),  
    ("eats_meat", "is_carnivore"),
    ("has_tawny_color", "is_tawny"),
    ("has_dark_spots", "is_spotted"),
    (("is_mammal", "is_carnivore"), "is_predator"),
    (("is_tawny", "is_spotted", "is_carnivore"), "is_cheetah"),
    (("is_tawny", "has_stripes", "is_carnivore"), "is_tiger"),
]

print(" Scenario 1: Cheetah ")
final_facts1 = forward_chaining(facts1, rules)

print("Final inferred facts (Cheetah):")
for f in sorted(final_facts1):
    print("-", f)
print("\n" + "="*50 + "\n")

facts2 = {"has_fur", "eats_meat", "has_tawny_color", "has_stripes"}

print(" Scenario 2: Tiger ")
final_facts2 = forward_chaining(facts2, rules)

print("Final inferred facts (Tiger):")
for f in sorted(final_facts2):
    print("-", f)

