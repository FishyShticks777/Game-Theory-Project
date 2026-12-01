import random




class Neighborhood:
    def __init__(self, neighborhood_array, rows, columns):
        self.neighborhood_array = neighborhood_array
        self.rows = rows
        self.columns = columns
      

class AlwaysDefect:
    def Play(self, round, last_move_from_opponent=""):
        if random.random() < 0.1:
            return ["C", True]
        else:
            return ["D", False]
        
    def Reset(self):
        return

class TitForTat:        
    def Play(self, round, last_move_from_opponent=""):
        if round == 0:
            if random.random() < 0.1:
                return ["D", True]
            else:
                return ["C", False]
                
        if last_move_from_opponent == "C":
            if random.random() < 0.1:
                return ["D", True]    
            return ["C", False]
            
        else:
            if random.random() < 0.1:
                return ["C", True]
            else:
                return ["D", False]
            
    def Reset(self):
        return

class Grudger:

    def __init__(self):
        self.grudge = False

    def Play(self, round, last_move_from_opponent=""):
        if round == 0:
            if random.random() < 0.1:
                return ["D", True]
            else:
                return ["C", False]
        
        if last_move_from_opponent == "D":
            self.grudge = True


        if self.grudge:
            if random.random() < 0.1:
                return ["C", True]
            else:
                return ["D", False]
        else:
            if random.random() < 0.1:
                return ["D", True]
            else:   
                return ["C", False]

    def Reset(self):
        self.grudge = False
        


class Tester:

    def __init__(self):
        self.exploit = False

    def Play(self, round, last_move_from_opponent=""):
        if round == 0:
            if random.random() < 0.1:
                return ["C", True]
            else:
                return ["D", False]
                
        if round == 1:
            if random.random() < 0.1:
                return ["D", True]
            else:
                return ["C", False]
        
        if round == 2 and last_move_from_opponent == "D":
            if random.random() < 0.1:
                return ["D", True]
            else:
                return ["C", False]
        
        elif round == 2 and last_move_from_opponent == "C":
            self.exploit = True

        if self.exploit:
            if round % 2 == 1:
                if random.random() < 0.1:
                    return ["D", True]
                else:
                    return ["C", False]
                    
            elif round % 2 == 0:
                if random.random() < 0.1:
                    return ["C", True]
                else:
                    return ["D", False]
        else:
            if last_move_from_opponent == "C":
                if random.random() < 0.1:
                    return ["D", True]
                else:
                    return ["C", False]

            else:
                if random.random() < 0.1:
                    return ["C", True]
                else:
                    return ["D", False]

    def Reset(self):
        self.exploit = False


class AlwaysCooperate:
    def Play(self, round, last_move_from_opponent=""):
        if random.random() < 0.1:
            return ["D", True]
        else:
            return ["C", False]
    def Reset(self):
        return


class TitForTwoTats:
    def __init__(self):
        self.moves = []

    def Play(self, round, last_move_from_opponent=" "):

        self.moves += last_move_from_opponent
        if round < 2:
            if random.random() < 0.1:
                return ["D", True]
            else:
                return ["C", False]
        else:
            if self.moves[-2:] == ["D", "D"]:
                if random.random() < 0.1:
                    return ["C", True]
                else:
                    return ["D", False]
            else:
                if random.random() < 0.1:
                    return ["D", True]
                else:
                    return ["C", False]

    def Reset(self):
        self.moves = []


def PlayGame(neighborhood, rows, columns, rounds=20):
    p1_points = 0
    p2_points = 0
    total_neighborhood_points = 0
    
    for row in range(rows):
        for column in range(columns):

            for row_offset in (-1, 0, 1):
                for column_offset in (-1, 0, 1):


                    if row_offset == 0 and column_offset == 0:
                        continue

                    neighbor_row = row + row_offset
                    neighbor_column = column + column_offset

                    if 0 <= neighbor_row < rows and 0 <= neighbor_column < columns:
                        if neighbor_row > row or (neighbor_row == row and neighbor_column > column): #much clearer logic to understand doesn't change code functionality i just like it this way albeit slightly less efficient.
                            p1_points = 0
                            p2_points = 0
                            p1_move_log = f"[{row}, {column}] moves:\n"
                            p2_move_log = f"[{neighbor_row}, {neighbor_column}] moves:\n"

                            for i in range(rounds):
                                if i == 0:
                                    p1_choice = neighborhood[row][column].Play(i)
                                    p2_choice = neighborhood[neighbor_row][neighbor_column].Play(i)
                                else:
                                    p1_choice = neighborhood[row][column].Play(i, p2_past_choice[0])
                                    p2_choice = neighborhood[neighbor_row][neighbor_column].Play(i, p1_past_choice[0])
                                
                                p1_move_log += f" {p1_choice[0]} [noise: {p1_choice[1]}] \n"
                                p2_move_log += f" {p2_choice[0]} [noise: {p2_choice[1]}] \n"
                                
                                if p1_choice[0] == "C" and p2_choice[0] == "C":
                                    p1_points +=3
                                    p2_points +=3
                                elif p1_choice[0] == "D" and p2_choice[0] == "C":
                                    p1_points +=5
                                elif p1_choice[0] == "C" and p2_choice[0] == "D":
                                    p2_points+=5
                                else:
                                    p1_points +=1
                                    p2_points +=1

                                p1_past_choice = p1_choice[0]
                                p2_past_choice = p2_choice[0]

                            print(f"\n{p1_move_log}{p2_move_log}")
                            print(f"[{row}, {column}] Points: {p1_points}\n\n[{neighbor_row}, {neighbor_column}] Points: {p2_points}")
                            neighborhood[row][column].Reset()
                            neighborhood[neighbor_row][neighbor_column].Reset()
                            
                            total_neighborhood_points += p1_points
                            total_neighborhood_points += p2_points
                            
                            
                            
    print(f"Total neighborhood points: {total_neighborhood_points}")   
    print(f"Rounds played per matchup: {rounds}\n\n")         
        
        
        

# neighborhood1_array = [[TitForTat(), TitForTat(), TitForTat(), TitForTat(), TitForTat()],
#                 [TitForTat(), TitForTat(), TitForTat(), TitForTat(), TitForTat()],
#                 [TitForTat(), TitForTat(), AlwaysDefect(), TitForTat(), TitForTat()],
#                 [TitForTat(), TitForTat(), TitForTat(), TitForTat(), TitForTat()],
#                 [TitForTat(), TitForTat(), TitForTat(), TitForTat(), TitForTat()]]

# neighborhood2_array = [[AlwaysDefect(), AlwaysDefect(), AlwaysDefect(), AlwaysDefect(), AlwaysDefect()],
#                  [AlwaysDefect(), AlwaysDefect(), AlwaysDefect(), AlwaysDefect(), AlwaysDefect()],
#                  [AlwaysDefect(), AlwaysDefect(), TitForTat(), AlwaysDefect(), AlwaysDefect()],
#                  [AlwaysDefect(), AlwaysDefect(), AlwaysDefect(), AlwaysDefect(), AlwaysDefect()],
#                  [AlwaysDefect(), AlwaysDefect(), AlwaysDefect(), AlwaysDefect(), AlwaysDefect()]] 



#neighborhood1_array = [[TitForTat(), TitForTat(), TitForTat()],
  #                      [TitForTat(), AlwaysDefect(), TitForTat()],
 #                       [TitForTat(), TitForTat(), TitForTat()]]


#neighborhood2_array = [[AlwaysDefect(), AlwaysDefect(), AlwaysDefect()],
 #                      [AlwaysDefect(), TitForTat(), AlwaysDefect()],
  #                     [AlwaysDefect(), AlwaysDefect(), AlwaysDefect()]]


#neighborhood1 = Neighborhood(neighborhood1_array, 5, 5)         #Result: Neighborhood 1: 8024 points, Neighborhood 2: 2904 points on a 5x5 neighborhood grid
#neighborhood2 = Neighborhood(neighborhood2_array, 5, 5)

#neighborhood1 = Neighborhood(neighborhood1_array, 3, 3)       #Result: Neighborhood 1: 1784 points, Neighborhood 2: 824 points on a 3x3 neighborhood grid
#neighborhood2 = Neighborhood(neighborhood2_array, 3, 3)




#print("Neighborhood 1:\n=====================\n\n")
#PlayGame(neighborhood1.neighborhood_array, neighborhood1.rows, neighborhood1.columns)
#print("\nNeighborhood 2:\n=====================\n\n")
#PlayGame(neighborhood2.neighborhood_array, neighborhood2.rows, neighborhood2.columns)        



# neighborhood_test_array = [[Grudger(), TitForTat()]]           # Result: Total Cooperation from Both Sides.
# print("Neighborhood Test:\n=====================\n\n")
# PlayGame(neighborhood_test_array, 1, 2)                          


#neighborhood_test_2_array = [[Grudger(), AlwaysDefect()],
#                             [TitForTwoTats(), AlwaysCooperate()]]
#neighborhood_test_2 = Neighborhood(neighborhood_test_2_array, 2, 2)  # Result: Grudger will defect after AlwaysDefect defects. Results are Exactly like the Cooperator vs Defector scenario.
                             
#print("Neighborhood Test 2:\n=====================\n\n")
#PlayGame(neighborhood_test_2.neighborhood_array, neighborhood_test_2.rows, neighborhood_test_2.columns)                         

neighborhood_test_3_array = [[Tester(), AlwaysDefect()]]
neighborhood_test_3 = Neighborhood(neighborhood_test_3_array, 1, 2)
PlayGame(neighborhood_test_3.neighborhood_array, neighborhood_test_3.rows, neighborhood_test_3.columns) # Result: Tester loses badly to always defect by having 10 points less.


# neighborhood_test_4_array = [[Tester(), TitForTat()]]
# neighborhood_test_4 = Neighborhood(neighborhood_test_4_array, 1, 2)
# PlayGame(neighborhood_test_4.neighborhood_array, neighborhood_test_4.rows, neighborhood_test_4.columns) # Result: Tester and Tit for Tat tie with each other because the two defections and cooperations and final mutual cooperation after the first few sequences cancel out.


# neighborhood_test_4_array = [[Tester(), Grudger()]]
# neighborhood_test_4 = Neighborhood(neighborhood_test_4_array, 1, 2)
# PlayGame(neighborhood_test_4.neighborhood_array, neighborhood_test_4.rows, neighborhood_test_4.columns)  # Result: Tester loses to Grudger by 5 points because after the first defection, Grudger doesn't forgive and goes to always defect

#FINAL TEST FOR DAY 6. THIS WILL SHOW HOW TESTER EXPLOITS AN ALWAYS COOPERATING NAIVE ALGORIHTM!!!!

# neighborhood_test_5_array = [[Tester(), AlwaysCooperate()]]
# neighborhood_test_5 = Neighborhood(neighborhood_test_5_array, 1, 2)
# PlayGame(neighborhood_test_5.neighborhood_array, neighborhood_test_5.rows, neighborhood_test_5.columns, random.randint(5, 20)) # Tester took advantage of the naive Always Cooperate method and Alternated between Defection and Cooperation to be safe. Ultimately, Tester won by 50 points with the scores being 80 for Tester and 30 for Always Cooperate. 

#lets see now how tit for two tats plays

# neighborhood_test_6_array = [[TitForTwoTats(), AlwaysDefect()]]
# neighborhood_test_6 = Neighborhood(neighborhood_test_6_array, 1, 2)
# PlayGame(neighborhood_test_6.neighborhood_array, neighborhood_test_6.rows, neighborhood_test_6.columns, random.randint(5, 20)) #Tit for Two Tats was a super forgiving strategy and thus it lost to Always Defect by 10 points in a 6 round game (4, 14).
#neighborhood_test_7_array = [[TitForTat(), TitForTwoTats()]]
#neighborhood_test_7 = Neighborhood(neighborhood_test_7_array, 1, 2)
#PlayGame(neighborhood_test_7.neighborhood_array, neighborhood_test_7.rows, neighborhood_test_7.columns) # Since TitForTwoTats never faced two consecutive defections, it always cooperated with Tester because Tester alternated between Defection and Cooperation to exploit this strategy











# I am concluding testing for Tit for Two tats as I have a good understanding on how everything will play out, however while this method seems highly inefficient, we haven't added noise to these games yet. I will re-test ALL of the algorithms to see how they play with noise.



