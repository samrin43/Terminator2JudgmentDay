

class SimulationStatistics:
     def __init__(self):
         self.truns_completed = 0
         self.john_damage_taken = 0
         self.t800_damage_taken = 0
         self.t1000_damage_taken = 0
         self.events = []

     def record_turn(self):
         self.truns_completed += 1
     def record_damage(self, agent_name, damage):
         if agent_name == "John Conner":
             self.john_damage_taken += damage
         elif agent_name == "T-800 Guardian":
             self.t800_damage_taken += damage
         elif agent_name == "T-1000 Adversary":
             self.t1000_damage_taken += damage

     def record_event(self, event):
         self.events.append(event)

     def display(self, john, t800, t1000, outcome):
         print("\n======= SIMULATION STATISTICS ========")
         print("\nTurns completed:", self.truns_completed)

         print("\nFINAL AGENT HEALTH")
         print("\nJohn Conner", john.health)
         print("\nT-800", t800.health)
         print("\nT-1000", t1000.health)

         print("\nDAMAGE RECEIVED")
         print("\nJohn Conner", self.john_damage_taken)
         print("\nT-800", self.t800_damage_taken)
         print("\nT-1000", self.t1000_damage_taken)

         print("\nFINAL OUTCOME", outcome)
         print("\nSIMULATION EVENTS")

         for event in self.events:
             print("-", event)

         print("\n=====================================")






















