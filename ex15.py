import json


class Pacient:
    def __init__(self, seq, name, gravity):
        self.seq = seq
        self.name = name
        self.gravity = gravity


class PacientList:
    def __init__(self):
        self.list = []

    def call_next(self):
        if len(self.list) == 0:
            return None

        return self.list.pop(0)

    def add(self, pacient: Pacient):
        self.list.append(pacient)

        index = len(self.list)-1

        next = index-1
        while (next >= 0 and self.list[next].gravity < pacient.gravity):
            self.list[next], self.list[index] = self.list[index], self.list[next]
            index = next
            next -= 1

if __name__ == "__main__":
    json_list = """
    [{"seq": 1, "nome": "José", "gravidade": 2},
    {"seq": 2, "nome": "Márcia", "gravidade": 3},
    {"seq": 3, "nome": "André", "gravidade": 2},
    {"seq": 4, "nome": "Bruna", "gravidade": 5}]
    """
    pacients = json.loads(json_list)
    pacients_queue = PacientList()

    for p in pacients:
        pacients_queue.add(Pacient(p["seq"], p["nome"], p["gravidade"]))

    while (current := pacients_queue.call_next()) != None:
        print("="*20)
        print("Seq: ",current.seq)
        print("Name: ",current.name)
        print("Gravity: ",current.gravity)



            
