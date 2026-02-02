from mlicencse import verifyLizenz, split_groups


if __name__ == "__main__":
    userLizenz = input("Bsp.: ____-____-____-____\nGib deinen Lizenzkey ein: ")
    
    if verifyLizenz(userLizenz):
        print("Lizenz gültig")
    else:
        print("Lizenz ungültig")