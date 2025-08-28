class InferenceEngine:
    def __init__(self):
        self.facts = set()
        self.rules = []

    def add_fact(self, fact):
        """Add a fact to the knowledge base."""
        self.facts.add(fact)

    def add_rule(self, antecedents, consequent):
        """
        Add a rule of the form:
        IF antecedents THEN consequent
        antecedents: list of conditions (strings)
        consequent: single condition (string)
        """
        self.rules.append((set(antecedents), consequent))

    def infer(self):
        """Run forward chaining until no new facts are inferred."""
        added_new_fact = True
        while added_new_fact:
            added_new_fact = False
            for antecedents, consequent in self.rules:
                if antecedents.issubset(self.facts) and consequent not in self.facts:
                    self.facts.add(consequent)
                    added_new_fact = True
        return self.facts

engine = InferenceEngine()

initial_facts = ["has_fur", "eats_meat", "has_tawny_color", "has_dark_spots"]
for fact in initial_facts:
    engine.add_fact(fact)

engine.add_rule(["has_fur"], "is_mammal")
engine.add_rule(["is_mammal", "eats_meat"], "is_carnivore")
engine.add_rule(["has_tawny_color", "has_dark_spots"], "is_cheetah")
engine.add_rule(["has_tawny_color", "is_carnivore"], "is_cat_family")

final_facts = engine.infer()

print("Final Inferred Facts:")
for fact in final_facts:
    print("-", fact)
