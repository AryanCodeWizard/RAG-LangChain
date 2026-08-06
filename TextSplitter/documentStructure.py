#for marnodowns ,code based documents etc

#one of the mpat used 
#rescursive character text splitting ->> \n\n,\n,'-'," "->paragragh,sentence,word ,chars


from langchain_text_splitters import RecursiveCharacterTextSplitter, Language


text = """
# 1. Define the class (the blueprint)
class Dog:
    # The constructor method initializes new instances of the class
    def __init__(self, name, breed):
        self.name = name    # Instance attribute
        self.breed = breed  # Instance attribute

    # A method (a function defined inside a class)
    def bark(self):
        return f"{self.name} says Woof!"

    # Another method using class data
    def get_details(self):
        return f"{self.name} is a {self.breed}."

# 2. Create objects (instances) from the class
dog_one = Dog("Buddy", "Golden Retriever")
dog_two = Dog("Luna", "German Shepherd")

# 3. Access attributes and call the methods
print(dog_one.get_details())  # Output: Buddy is a Golden Retriever.
print(dog_two.bark())         # Output: Luna says Woof!

"""
splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size=300,
    chunk_overlap=2,
)

chunks=splitter.split_text(text)
print(len(chunks))
print(chunks)
