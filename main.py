from hf import generate_response
import time

def temps():
    print("=" * 70)
    print("Advanced prompt engineering")
    print("=" * 70)

    print("\nPART 1: Temp exploration")
    base = input("Enter a creative prompt: ").strip()

    for t, label in [(0.1, "LOW (0.1) - Deterministic"),
                     (0.5, "MEDIUM (0.5) - Balanced"),
                     (0.9, "HIGH (0.9) - Creative")]:
        print(f"\n--- {label} ---")
        print(generate_response(base, temperature=t, max_tokens=512))
        time.sleep(1)

    print("\nPART 2: Instruction-based outputs")
    topic = input("Choose a topic (e.g., climate change, space exploration): ").strip()
    prompts = [
        f"Summarize key facts about {topic}.",
        f"Explain {topic} like I'm 10 years old.",
        f"Write a pro/con list about {topic}",
        f"Create a fictional newsheadline about {topic}."
    ]
    for i, p in enumerate(prompts, 1):
        print(f"\n--- INSTRUCTION {i} --\n{p}")
        print(generate_response(p, temperature=0.7, max_tokens=512))
        time.sleep(1)

    print("\nPART 3: Your own instruction prompt")
    custom = input("Enter your intruction-based prompt: ").strip()
    try:
        temp = float(input("Set temp (0.1 to 0.9): "))
        if not (0.1 <= temp <= 1.0): raise ValueError
    except ValueError:
        temp = 0.7
    
    print(f"---YOUR PROMPT--- @ temp {temp}")
    print(generate_response(custom, temperature=temp, max_tokens=512))

def psudo_stream(text, delay = 0.013):
    for ch in text:
        print(ch, end="", flash=True)
        time.sleep(delay)
    print()

def bonus_stream():
    choice = input("\nBONUS: streaming-like output? (y/n)")
    if choice == "y":
        p = choice("Enter a prompt: ")
        out = generate_response(p, temperature=0.7, max_tokens=512)
        print("\nStreaming-like response (not real streaming): ")
        psudo_stream(out)

if __name__ == "__main__":
    temps()
    bonus_stream()