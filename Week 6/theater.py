class Theater:
    def _init_(self, rows, cols):
        self.seats = []
        for i in range(rows):
            row = []
            for j in range(cols):
                row.append("O")
            self.seats.append(row)

    def book_seat(self, row, col):
        if self.seats[row][col] == "O":
            self.seats[row][col] = "X"
            return True
        else:
            return False

    def cancel_booking(self, row, col):
        if self.seats[row][col] == "X":
            self.seats[row][col] = "O"
            return True
        else:
            return False

    def available_seats(self):
        count = 0
        for i in range(len(self.seats)):
            for j in range(len(self.seats[i])):
                if self.seats[i][j] == "O":
                    count += 1
        return count

t = Theater(3, 4)

print(t.available_seats())  

t.book_seat(1, 2)
t.book_seat(0, 0)

print(t.available_seats())  

t.cancel_booking(1, 2)

print(t.available_seats())  

print(t.seats)