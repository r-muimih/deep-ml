def chance_if_switch(doors, opened, host_knows):
    # doors: how many doors there are; the prize is behind one at random, and you picked door 1
    # opened: how many of the other doors the host opened, all of them empty
    # host_knows: True if the host knows where the prize is (he only opens empty doors),
    #             False if he opened doors at random and they happened to be empty
    # return the chance you win if you switch to one particular other door that's still closed
    if doors < 3 or opened < 0 or opened > doors - 2:
        raise ValueError("need doors >= 3 and 0 <= opened <= doors - 2")
    if host_knows:
        # the prize is among the other doors with chance (doors-1)/doors,
        # and the host's careful opening leaves it spread over the closed ones
        return (doors - 1) / (doors * (doors - 1 - opened))
    # random opening: the "all empty" evidence rules out only the opened doors
    return 1 / (doors - opened)