def ft_count_harvest_recursive(rec=None):
    if rec == 0:
        return
    if (rec is None):
        Days = int(input("Days until harvest: "))
        ft_count_harvest_recursive(Days - 1)
        print(f"Day {Days}")
        print("Harvest time!")
    else:
        ft_count_harvest_recursive(rec - 1)
        print(f"Day {rec}")
