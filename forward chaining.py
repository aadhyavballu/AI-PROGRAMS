def forward_chaining(facts, rules, goal): 
while True: 
new_fact= False 
 
 
forconditions, conclusion in rules: 
if all(cin facts for c in conditions): 
if conclusion not in facts: facts.add(conclusion) print("New Fact Added:", conclusion) new_fact = True 
 
if goal in facts: 
return True 
 
if not new_fact: 
returnFalse 
 
 
 
facts = {"A", "B"} 
 
 
rules = [ 
(["A", "B"], "C"), 
(["C"], "D") 
] 
 
 
goal = "D" 
 
print("Initial Facts:", sorted(facts)) 
 
 
if forward_chaining(facts, rules, goal): 
print("Goal", goal, "Achieved Successfully!") 
else: 
print("Goal Not Achieved!") 
 
 
 
 
 
 
 
