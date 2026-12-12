def ft_count_harvest_iterative():
    Days = int(input("Days until harvest: "))
    Days = range(Days)
    for Days in Days:
        print(f"Day {Days + 1}")
    print("Harvest time!")
