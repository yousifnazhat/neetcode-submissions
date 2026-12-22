class TextProcessor:
    # Implement method overloading for format_text method
    def format_text(self, word1: str) -> str:
        print(f"{upper(word1)}")
    #original method to be overloaded

    def format_text(self, *args: str) -> str:
        combined = ""

        for word in args:
            combined = combined +  word
        return combined 
            


# Don't modify the code below
processor = TextProcessor()
print(processor.format_text("hello"))
print(processor.format_text("hello", "world"))
