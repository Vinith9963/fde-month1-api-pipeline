def greet_user(name: str) -> str:
    return f"Hello, {name}! Welcome to our application."

def main():
    message = greet_user("Vinith")
    print(message)
    
if __name__ == "__main__":
    main()