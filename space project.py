import time
class Astronaut:
    def __init__(self,name,role,experience_years,health=100):
        self.name=name
        self.role=role
        self.health=health
        self.experience_years=experience_years

    def perform_spacewalk(self):
        self.health-=10
        if(self.health<0):
            self.health=0
        print(self.health)

    def recover(self):
        self.health+=5
        print(self.health)

    def __str__(self):
        return f"Name:{self.name}\nRole:{self.role}\nHealth:{self.health}\nExperience_years:{self.experience_years}"


class Spacecraft:
     def __init__(self,name,fuel_level,distance):
         self.name=name
         self.fuel_level=fuel_level
         self.crew=[]
         self.distance=distance
         self.success = True

     def add_crew(self):
         print("Enter crew details:")
         name=input("Enter name of crew: ")
         while(name!='q'):
             role=input("Enter role of crew: ")
             experience_years=int(input("Enter experience years: "))
             ast=Astronaut(name,role,experience_years)
             self.crew.append(ast)
             name = input("Enter name of crew(q to quit): ")


     def launch(self):
         fuel_needed=self.distance*0.5
         if(0<self.fuel_level<fuel_needed):
             print("Risky!!low fuel level")
             time.sleep(3)
             n = 3
             while (n >= 0):
                 print(n)
                 time.sleep(3)
                 n -= 1
             time.sleep(6)
             print("Launch!!!!!!!!!!!")
         elif(self.fuel_level==0):
             print("Danger!!No fuel")
             n = 3
             while (n >= 0):
                 print(n)
                 time.sleep(3)
                 n -= 1
             time.sleep(6)
             print("Launch!!!!!!!!!!!")

         else:
             print("Checking fuel level")
             time.sleep(2)
             print("-")
             time.sleep(2)
             print("---")
             time.sleep(2)
             print("-----")
             time.sleep(4)
             print(f"Fuel level:{self.fuel_level}\n Good!!\nReady to launch in:")
             time.sleep(3)
             n=3
             while(n>=0):
              print(n)
              time.sleep(3)
              n-=1
             time.sleep(6)
             print("Launch!!!!!!!!!!!")

     def travel(self):
      t=self.distance
      self.distance=0
      while(self.distance<t):
          if(self.fuel_level>=2):
           self.distance+=1
           self.fuel_level-=2
           time.sleep(1)
           print(f"Distance travelled:{self.distance}AU")
           time.sleep(1)
           print(f"Remaining fuel level:{self.fuel_level}\n")
          else:
           break
      if(self.distance==t):
       time.sleep(3)
       print("On Ground !!\nMission sucessful")

      else:
          time.sleep(3)
          self.success=False
          print("Crash!!\nMission failed")



     def crewmember(self):
          time.sleep(2)
          for g in self.crew:
              time.sleep(3)
              print(g)
              print("\n")


name=input("Enter name of spacecraft: ")
fuel_level=int(input("Enter fuel level: "))
distance=int(input("Enter distance need to be traveled in AU: "))
s=Spacecraft(name,fuel_level,distance)
s.add_crew()
print("The crewmembers are:\n")
s.crewmember()
s.launch()
s.travel()
if(s.success):
 print("Congraduation on landing!!! now astronauts are ready to get out of spacecraft")
 k=int(input("Enter which crewmember you need to operate(0- ): \n"))

 astr=s.crew[k]


 while True:
   b=input("'w' to move in the planet\n'r' to use medikit\n'q' to quit \n")
   if(b=='w'):
     astr.perform_spacewalk()
     print(astr)
     if(astr.health<=0):
      print(f"Too bad!!\n Astronaut number {k} has died\n Astronaut {astr.name} is dead ")
      astr[k]=0

     time.sleep(3)

   elif (b=='r'):
     astr.recover()
     print(astr)
     time.sleep(3)
   elif (b=='q'):
    break

   else:
     print("Invalid option")


else:
    print("Pour more fuels next time!")
