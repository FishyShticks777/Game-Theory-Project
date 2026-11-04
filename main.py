import os


class Neighborhood:
    def __init__(self, neighborhood_array, rows, columns):
        self.neighborhood_array = neighborhood_array
        self.rows = rows
        self.columns = columns

class Defector:
    def Play(self, round, last_move_from_opponent=""):
        return "D"

class Cooperator:        
    def Play(self, round, last_move_from_opponent=""):
        if round == 0:
            return "C"
        if last_move_from_opponent == "C":
            return "C"
        else:
            return "D"
    

def PlayGame(neighborhood, rows, columns):
    rounds = 20
    p1_points = 0
    p2_points = 0
    p1_move_log = "Player 1 moves:"
    p2_move_log = "Player 2 moves:"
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
                        if (neighbor_row, neighbor_column) > (row, column):
                            p1_points = 0
                            p2_points = 0
                            p1_move_log = "Player 1 moves:"
                            p2_move_log = "Player 2 moves:"

                            for i in range(rounds):
                                if i == 0:
                                    p1_choice = neighborhood[row][column].Play(i)
                                    p2_choice = neighborhood[neighbor_row][neighbor_column].Play(i)
                                else:
                                    p1_choice = neighborhood[row][column].Play(i, p2_past_choice)
                                    p2_choice = neighborhood[neighbor_row][neighbor_column].Play(i, p1_past_choice)
                                
                                p1_move_log += f" {p1_choice} "
                                p2_move_log += f" {p2_choice} "
                                
                                if p1_choice == "C" and p2_choice == "C":
                                    p1_points +=3
                                    p2_points +=3
                                elif p1_choice == "D" and p2_choice == "C":
                                    p1_points +=5
                                elif p1_choice == "C" and p2_choice == "D":
                                    p2_points+=5
                                else:
                                    p1_points +=1
                                    p2_points +=1

                                p1_past_choice = p1_choice
                                p2_past_choice = p2_choice

                            print(f"\n{p1_move_log}\n\n{p2_move_log}")
                            print(f"\nPlayer 1 Points: {p1_points}\nPlayer 2 Points: {p2_points}")

                            total_neighborhood_points += p1_points
                            total_neighborhood_points += p2_points

    print(f"Total neighborhood points: {total_neighborhood_points}")            
        




'''neighborhood1_array = [[Cooperator(), Cooperator(), Cooperator(), Cooperator(), Cooperator()],
                [Cooperator(), Cooperator(), Cooperator(), Cooperator(), Cooperator()],
                [Cooperator(), Cooperator(), Defector(), Cooperator(), Cooperator()],
                [Cooperator(), Cooperator(), Cooperator(), Cooperator(), Cooperator()],
                [Cooperator(), Cooperator(), Cooperator(), Cooperator(), Cooperator()]]

neighborhood2_array = [[Defector(), Defector(), Defector(), Defector(), Defector()],
                 [Defector(), Defector(), Defector(), Defector(), Defector()],
                 [Defector(), Defector(), Cooperator(), Defector(), Defector()],
                 [Defector(), Defector(), Defector(), Defector(), Defector()],
                 [Defector(), Defector(), Defector(), Defector(), Defector()]] 
'''


neighborhood1_array = [[Cooperator(), Cooperator(), Cooperator()],
                        [Cooperator(), Defector(), Cooperator()],
                        [Cooperator(), Cooperator(), Cooperator()]]


neighborhood2_array = [[Defector(), Defector(), Defector()],
                       [Defector(), Cooperator(), Defector()],
                       [Defector(), Defector(), Defector()]]



neighborhood1 = Neighborhood(neighborhood1_array, 3, 3)
neighborhood2 = Neighborhood(neighborhood2_array, 3, 3)


print("Neighborhood 1:\n=====================\n\n")
PlayGame(neighborhood1.neighborhood_array, neighborhood1.rows, neighborhood1.columns)
print("\nNeighborhood 2:\n=====================\n\n")
PlayGame(neighborhood2.neighborhood_array, neighborhood2.rows, neighborhood2.columns)
