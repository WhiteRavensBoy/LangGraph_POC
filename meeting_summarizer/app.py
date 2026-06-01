from graph import graph

with open("source\\transcript_001.txt") as f:
    transcript = f.read()
    print("reading transcription...")

result = graph.invoke(
    {
        "transcript": transcript
    }
)

print("\nSUMMARY")
print(result["summary"])

print("\nACTION ITEMS")
print(result["action_items"])

print("\nDECISIONS")
print(result["decisions"])