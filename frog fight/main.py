
class frog_stats:

    hp = 0
    gamage = None
    penis = None

    def __init__(self, hp = None, gamage = None, penis = None):
        self.hp = hp
        self.gamage = gamage
        self.penis = penis


frog = frog_stats(100, 5, 25)






class player_stats:
    gamage = None
    mana = None





def frog_draw():
    green = "\033[92m"
    yellow = "\033[93m"
    reset = "\033[0m"

    frog_art = r'''
       @....@
      (------)
     (        )
    (  >____<  )
   (____________)
     ^^      ^^
    '''

    print(f"{green}{frog_art}{reset}")
    print(f"{yellow}HP: {frog.hp}    DAMAGE: {frog.gamage}{reset}")


if __name__ == "__main__":
    frog_draw()


