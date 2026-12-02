groupe_A = {"Python", "C", "SQL", "Git",} 
groupe_B = {"Python", "Java", "SQL", "Linux"}
print(groupe_A.intersection(groupe_B))  
print(groupe_A.difference(groupe_B))
print(groupe_B.difference(groupe_A))
print(groupe_A.union(groupe_B))
print(groupe_A.issuperset(groupe_B))