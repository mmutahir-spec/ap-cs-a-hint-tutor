
import re


def generate_hint(code: str, question: str, level: int) -> str:
    combined = (question + "\n" + code).lower()

    # Identify the likely programming concept
    is_array = (
    "array" in combined
    or "index" in combined
    or "arrayindexoutofboundsexception" in combined
    or bool(re.search(r"\b\w+\s*\[[^\]]+\]", code))
)

    is_string_comparison = (
        "string comparison" in question.lower()
        or "compare strings" in question.lower()
        or "equals" in question.lower()
        or ".equals(" in code.lower()
        or "==" in code and "string" in combined
    )

    is_loop = (
        "loop" in combined
        or "for" in question.lower()
        or "while" in question.lower()
        or bool(re.search(r"\b(for|while)\s*\(", code))
    )

    is_conditional = (
        "if" in question.lower()
        or "condition" in combined
        or bool(re.search(r"\bif\s*\(", code))
    )

    is_method = (
        "method" in combined
        or "return" in combined
        or "return" in code.lower()
    )

    # Level 1: Small hints
    if level == 1:
        if is_array:
            return "Look closely at how array indexes work. What is the first valid index, and what is the last?"

        if is_string_comparison:
            return "Think about how Java compares String objects. Are you comparing their contents or their references?"

        if is_loop:
            return "Trace your loop one iteration at a time. Pay attention to the starting value, stopping condition, and update."

        if is_conditional:
            return "Check whether your condition evaluates to true or false when you expect it to."

        if is_method:
            return "Follow the method from beginning to end. Does it return the value you expect?"

        return "Trace your program one statement at a time. Find the first point where the result differs from what you expected."

    # Level 2: More specific guidance
    if level == 2:
        if is_array:
            return "Remember that an array of length n has indexes from 0 through n - 1. Check every index your code accesses."

        if is_string_comparison:
            return "In Java, == checks whether two references point to the same object. Consider which String method compares their actual contents."

        if is_loop:
            return "Create a trace table showing the loop variable before each iteration. Check what happens when the stopping condition becomes false."

        if is_conditional:
            return "Write down the values of each variable used in your condition. Evaluate the entire Boolean expression manually."

        if is_method:
            return "Check every possible execution path. Does the method reach a return statement with the correct value?"

        return "Try a small example by hand. Record the value of each important variable after every statement."

    # Level 3: Strong guidance without giving the solution
    return (
        "Use print statements or a debugger to inspect the values immediately "
        "before the unexpected behavior. Check the relevant conditions, "
        "variable values, loop boundaries, and return values. Try to identify "
        "the exact statement causing the problem before changing your code."
    )


def basic_code_checks(code: str):
    notes = []

    if code.count("{") != code.count("}"):
        notes.append("Your opening and closing brace counts do not match.")

    if code.count("(") != code.count(")"):
        notes.append("Your opening and closing parenthesis counts do not match.")

    return notes
