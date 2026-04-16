def main():
    text = input("enter the text : ")
    for c in text:
        if c.lower() not in ["a","i","o","e","u"]:
            print(c,end="")
    print()
main()
