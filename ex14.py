#[{"seq": 1, "nome": "José", "gravidade": 2}, 
#{"seq": 2, "nome": "Márcia", "gravidade": 3}, 
#{"seq": 3, "nome": "André", "gravidade": 2}, 
#{"seq": 4, "nome": "Bruna", "gravidade": 5}]
import json

class Pacient:
    def __init__(self, seq, name, gravity):
        self.seq = seq
        self.name = name
        self.gravity = gravity

class PacientQueue:
    def __init__(self):
        self.queue = []

    def call_next(self):
        if len(self.queue) == 0:
            return None
        
        next = self.queue.pop(0)

        if len(self.queue) < 2:
            return next
        
        if self.queue[0].gravity < self.queue[1].gravity or (self.queue[0].gravity == self.queue[1].gravity and self.queue[0].seq > self.queue[1].seq):
            self.queue[0], self.queue[1] = self.queue[1], self.queue[0]

        return next

    def add(self, pacient: Pacient):
        self.queue.append(pacient)
        current_index = len(self.queue)-1
        parent_index = self.get_parent_index(current_index)
        while (parent_index != None and self.queue[parent_index].gravity < self.queue[current_index].gravity):
            self.queue[current_index] = self.queue[parent_index]
            self.queue[parent_index] = pacient
            current_index = parent_index
            parent_index = self.get_parent_index(current_index)
            

    def get_parent_index(self, index):
        if index == None or index <= 0 or index >= len(self.queue):
            return None

        return int((index-2)/2) if index % 2 == 0 else int((index-1)/2)

    def get_left_child_index(self, index):
        child = index * 2 + 1
        if child >= len(self.queue):
            return None

        return child
    
    def get_right_child_index(self, index):
        child = index * 2 + 2
        if child >= len(self.queue):
            return None

        return child

if __name__ == "__main__":
        json_list = """
        [{"seq": 1, "nome": "José", "gravidade": 2},
        {"seq": 2, "nome": "Márcia", "gravidade": 3},
        {"seq": 3, "nome": "André", "gravidade": 2},
        {"seq": 4, "nome": "Bruna", "gravidade": 5}]
        """

        pacients = json.loads(json_list)
        pacients_queue = PacientQueue()

        for p in pacients:
            pacients_queue.add(Pacient(p["seq"], p["nome"], p["gravidade"]))

            while (current := pacients_queue.call_next()) != None:
                print("="*20)
                print("Seq: ",current.seq)
                print("Name: ",current.name)
                print("Gravity: ",current.gravity)


 
