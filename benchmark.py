from ex14 import *
from ex15 import *
import random
import randomname
import time
import sys

if len(sys.argv) < 1:
    print("Insira o número de elementos para testar")
else:
    n = int(sys.argv[1])

pacients = []
for i in range(n):
    name = randomname.get_name()
    g = random.randrange(1,5)
    pacients.append(Pacient(i, name, g))


# Fila de prioridade
start_time = time.perf_counter()

queue = PacientQueue()
for p in pacients:
    queue.add(p)

end_time = time.perf_counter()
elapsed_time_heap = end_time - start_time

# Array Ordernado
start_time = time.perf_counter()

list = PacientList()
for p in pacients:
    list.add(p)

end_time = time.perf_counter()

elapsed_time_array = end_time - start_time

print(f"Tempo Fila de prioridade: {elapsed_time_heap:.4f} segundos")
print(f"Tempo Array ordernado: {elapsed_time_array:.4f} segundos")



