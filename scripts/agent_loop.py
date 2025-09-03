import random

def tool_math(expr):
    try:
        return str(eval(expr))
    except Exception as e:
        return f"error:{e}"

def planner(user_input):
    if any(ch.isdigit() for ch in user_input) and any(op in user_input for op in "+-*/"):
        return ("math", user_input)
    return ("answer", f"Echo: {user_input}")

def main():
    tests = ["What is 15*9?", "Tell me a fun fact"]
    for t in tests:
        action, payload = planner(t)
        if action == "math":
            out = tool_math(payload)
        else:
            out = payload
        print(f"Q: {t}\nA: {out}\n---")

if __name__ == "__main__":
    main()
