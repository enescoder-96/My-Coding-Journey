def hanoi(n, start, auxiliary, destination): # "n" represents the number of disks

    if n == 1:
            print(f"Disk {n}:, {start}, ->, {destination}")
            return # return ends the current recursive function call
    hanoi(n-1, start, destination, auxiliary) # move disks smaller than "n" to the auxiliary rod.

    print(f"Disk {n}: {start}, ->, {destination}") # move the biggest disk to the destination rod.

    hanoi(n-1, auxiliary, start, destination)  # move the smaller disks from the auxiliary rod to the destination rod using recursion.


n = int(input("Enter the number of disks: ")) # ask the user for the number of disks
hanoi(n, "K", "G", "H") # call the Hanoi function
