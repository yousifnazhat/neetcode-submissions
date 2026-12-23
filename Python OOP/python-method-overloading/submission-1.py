class TextProcessor:
    # Implement method overloading for format_text method
    def format_text(self, word1: str) -> str:
        print(f"{upper(word1)}")
    #original method to be overloaded

    def format_text(self, *args: str) -> str: ## *args collects all the arguments into a tuple.
        combined = "" 
        if len(args) == 1: #checks whether only one argument was passed. 
            return args[0].upper() #converts the first argument to uppercase.
        else:
            for word in args:
                combined = combined +  word #concatenates multiple arguments.
            return combined
            


# Don't modify the code below
processor = TextProcessor()
print(processor.format_text("hello"))
print(processor.format_text("hello", "world"))
