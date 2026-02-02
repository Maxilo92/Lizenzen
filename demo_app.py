from mlicencse import verify_license, split_groups


if __name__ == "__main__":
    userLizenz = input("Bsp.: ____-____-____-____\nGib deinen Lizenzkey ein: ")
    
    if verify_license(userLizenz):
        print("Lizenz gültig")
    else:
        print("Lizenz ungültig")