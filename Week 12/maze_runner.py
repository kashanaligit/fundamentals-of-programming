def main():
    maze = [
        ["S", ".", ".", "#", "."],
        ["#", "#", ".", "#", "."],
        [".", ".", ".", ".", "."],
        [".", "#", "#", "#", "#"],
        [".", ".", ".", ".", "E"]
    ]

    player_x, player_y = 0, 0

    print(f"Start position: ({player_x}, {player_y})")

    while True:
        move = input("Move (N/S/E/W): ").strip().upper()

        new_x, new_y = player_x, player_y

        # Determine movement
        if move == "N":
            new_y -= 1
        elif move == "S":
            new_y += 1
        elif move == "E":
            new_x += 1
        elif move == "W":
            new_x -= 1
        else:
            continue

        # Boundary check
        if not (0 <= new_x < 5 and 0 <= new_y < 5):
            print("You can't go there!")
            continue

        # Wall check
        if maze[new_y][new_x] == "#":
            print("There is a wall there!")
            continue

        # Valid move: update and print position first
        player_x, player_y = new_x, new_y
        print(f"Current position: ({player_x}, {player_y})")

        # Then check for exit (so Current position is printed even when stepping onto E)
        if maze[player_y][player_x] == "E":
            print("You found the exit! You win!")
            break


if __name__ == "__main__":
    main()
