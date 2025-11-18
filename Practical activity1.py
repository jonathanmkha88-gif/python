def main():
    username = input("Enter your username:")
    age = int(input("Enter your age:"))
    if age >= 18:
        print(f"hello,{username},you are eligable to vote.")
    else:
        print(f"sorry,{username},you are not eligable to vote.")
    for i in range(3):
        print(username)

main()
        