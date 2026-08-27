word_counts = {}
try:
    with open("article.txt", "r") as file:
        content = file.read().lower()
        words = content.split()

        for word in words:
            clean_word = word.strip(".,!?")
            word_counts[clean_word] = word_counts.get(clean_word, 0) + 1

    with open("report.txt", "w") as report_file:
        report_file.write ("=== word frequency report ===\n")
        report_file.write(f"total words:{len(words)}\n\n")

        for word, count in word_counts.items():
            report_file.write(f"'{word}': {count} times\n")

    print("✅ analysis complete ! report saves to 'report.txt'.")

except FileNotFoundError:
    print("❌ error: 'article.txt' not found! please create it first.")