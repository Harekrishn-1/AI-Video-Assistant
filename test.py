from dotenv import load_dotenv

load_dotenv()  # must run before the core imports

from main import run_pipeline

source = input("Enter YouTube URL or local file path: ").strip()
language = input("Language (english/hinglish): ").strip() or "english"

result = run_pipeline(source, language)
for key in ("title", "summary", "action_items", "key_decisions", "open_questions"):
    print("\n" + "=" * 60)
    print(key.upper())
    print("=" * 60)
    print(result[key])
